import io
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

import database
import ai
import export as export_module
from models import (
    OnboardRequest, OnboardResponse,
    JournalRequest, JournalResponse,
    EdgeActionRequest, SuccessResponse,
    AssignmentCompleteRequest, AssignmentCompleteResponse,
    NodeOut, EdgeOut, AssignmentOut, ConflictOut, GraphResponse,
)

# ── App setup ────────────────────────────────────────────────────────────────

app = FastAPI(title="CodeJournal API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialise DB tables on startup
database.init_db()


# ── Helper ───────────────────────────────────────────────────────────────────

def _row_to_node_out(row: dict) -> NodeOut:
    return NodeOut(
        id=row["id"],
        label=row["label"],
        tier=row["tier"],
        status=row["status"],
        confidence=row["confidence"],
    )


def _row_to_edge_out(row: dict) -> EdgeOut:
    return EdgeOut(
        id=row["id"],
        source_node_id=row["source_node_id"],
        target_node_id=row["target_node_id"],
        type=row["type"],
        rationale=row.get("rationale"),
        status=row["status"],
    )


# ── POST /onboard ────────────────────────────────────────────────────────────

@app.post("/onboard", response_model=OnboardResponse)
def onboard(req: OnboardRequest):
    # 1. Create user
    user_id = database.create_user(req.language)

    # 2. Call Gemini for starter nodes + first assignment
    try:
        gemini_result = ai.call_gemini_onboard(
            language=req.language,
            existing_knowledge=req.existing_knowledge,
            recent_confusion=req.recent_confusion,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Gemini onboard failed: {e}")

    # 3. Save starter nodes
    saved_nodes = []
    for node_data in gemini_result.get("nodes", []):
        label = node_data.get("label", "").strip()
        tier = node_data.get("tier", "Concept").strip()
        confidence = float(node_data.get("confidence", 0.5))
        if not label:
            continue
        node_id = database.save_node(user_id, label, tier, confidence)
        saved_nodes.append(NodeOut(
            id=node_id,
            label=label,
            tier=tier,
            status="normal",
            confidence=confidence,
        ))

    # 4. Save first assignment (no related nodes yet)
    assignment_text = gemini_result.get("assignment", "")
    assignment_id = database.save_assignment(user_id, assignment_text, [])

    return OnboardResponse(
        user_id=user_id,
        nodes=saved_nodes,
        assignment=assignment_text,
    )


# ── POST /journal ────────────────────────────────────────────────────────────

@app.post("/journal", response_model=JournalResponse)
def journal(req: JournalRequest):
    user = database.get_user(req.user_id)
    if not user:
        raise HTTPException(status_code=404, detail=f"User {req.user_id} not found")

    # 1. Save journal entry
    database.save_journal_entry(req.user_id, req.raw_text)

    # 2. NIM concept tagging (failure-safe)
    concept_tags = ai.extract_concept_tags(req.raw_text)

    # 3. Get current knowledge summary
    knowledge_summary = user.get("knowledge_summary") or ""

    # 4. Gemini God Prompt
    try:
        gemini_result = ai.call_gemini_god_prompt(
            language=user["language"],
            knowledge_summary=knowledge_summary,
            journal_entry=req.raw_text,
            concept_tags=concept_tags,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Gemini analysis failed: {e}")

    # 5. Save new nodes
    saved_nodes = []
    # Build a label→id map starting with existing nodes for edge resolution
    existing_nodes = database.get_nodes(req.user_id)
    label_to_id: dict = {n["label"].lower(): n["id"] for n in existing_nodes}

    for node_data in gemini_result.get("new_nodes", []):
        label = node_data.get("label", "").strip()
        tier = node_data.get("tier", "Concept").strip()
        confidence = float(node_data.get("confidence", 0.5))
        if not label:
            continue
        # Avoid duplicate labels for this user
        if label.lower() in label_to_id:
            node_id = label_to_id[label.lower()]
        else:
            node_id = database.save_node(req.user_id, label, tier, confidence)
            label_to_id[label.lower()] = node_id

        node_row = {
            "id": node_id,
            "label": label,
            "tier": tier,
            "status": "normal",
            "confidence": confidence,
        }
        saved_nodes.append(_row_to_node_out(node_row))

    # 6. Save new edges (skip if labels don't resolve)
    saved_edges = []
    for edge_data in gemini_result.get("new_edges", []):
        src_label = edge_data.get("source", "").strip().lower()
        tgt_label = edge_data.get("target", "").strip().lower()
        edge_type = edge_data.get("type", "SIMILARITY").strip()
        rationale = edge_data.get("rationale", "")

        src_id = label_to_id.get(src_label)
        tgt_id = label_to_id.get(tgt_label)

        if not src_id or not tgt_id:
            print(f"WARNING: Skipping edge '{src_label}' → '{tgt_label}' — label not found")
            continue

        edge_id = database.save_edge(src_id, tgt_id, edge_type, rationale)
        saved_edges.append(EdgeOut(
            id=edge_id,
            source_node_id=src_id,
            target_node_id=tgt_id,
            type=edge_type,
            rationale=rationale,
            status="pending",
        ))

    # 7. Handle conflicts — mark nodes as 'conflict'
    conflict_outs = []
    for conflict in gemini_result.get("conflicts", []):
        node_label = conflict.get("node_label", "").strip()
        reason = conflict.get("reason", "")
        node_id = label_to_id.get(node_label.lower())
        if not node_id:
            print(f"WARNING: Conflict node '{node_label}' not found, skipping")
            continue
        database.set_node_status(node_id, "conflict")
        conflict_outs.append(ConflictOut(node_label=node_label, reason=reason))

    # 8. Save assignment
    # Collect all node ids involved in this journal entry
    involved_node_ids = [n.id for n in saved_nodes]
    assignment_text = gemini_result.get("assignment", "")
    assignment_id = database.save_assignment(req.user_id, assignment_text, involved_node_ids)

    # 9. Update knowledge summary
    updated_summary = gemini_result.get("updated_summary", knowledge_summary)
    database.update_knowledge_summary(req.user_id, updated_summary)

    # 10. Return
    synthesis = gemini_result.get("synthesis", "")

    return JournalResponse(
        new_nodes=saved_nodes,
        new_edges=saved_edges,
        synthesis=synthesis,
        assignment=AssignmentOut(id=assignment_id, text=assignment_text),
        conflicts=conflict_outs,
    )


# ── GET /graph ───────────────────────────────────────────────────────────────

@app.get("/graph", response_model=GraphResponse)
def get_graph(user_id: int = Query(..., description="User ID")):
    user = database.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")

    nodes = [_row_to_node_out(n) for n in database.get_nodes(user_id)]
    edges = [_row_to_edge_out(e) for e in database.get_edges_for_user(user_id)]

    return GraphResponse(nodes=nodes, edges=edges)


# ── POST /edge/confirm ───────────────────────────────────────────────────────

@app.post("/edge/confirm", response_model=SuccessResponse)
def confirm_edge(req: EdgeActionRequest):
    database.update_edge_status(req.edge_id, "confirmed")
    return SuccessResponse(success=True)


# ── POST /edge/sever ─────────────────────────────────────────────────────────

@app.post("/edge/sever", response_model=SuccessResponse)
def sever_edge(req: EdgeActionRequest):
    database.update_edge_status(req.edge_id, "severed")
    return SuccessResponse(success=True)


# ── POST /assignment/complete ────────────────────────────────────────────────

@app.post("/assignment/complete", response_model=AssignmentCompleteResponse)
def complete_assignment(req: AssignmentCompleteRequest):
    assignment = database.get_assignment(req.assignment_id)
    if not assignment:
        raise HTTPException(status_code=404, detail=f"Assignment {req.assignment_id} not found")

    # Mark assignment completed
    database.complete_assignment(req.assignment_id)

    # Resolve related conflict nodes
    resolved_ids = []
    related_str = assignment.get("related_node_ids") or ""
    if related_str:
        node_ids = [int(x.strip()) for x in related_str.split(",") if x.strip().isdigit()]
        related_nodes = database.get_nodes_by_ids(node_ids)
        for node in related_nodes:
            if node["status"] == "conflict":
                database.set_node_status(node["id"], "resolved")
                resolved_ids.append(node["id"])

    return AssignmentCompleteResponse(success=True, resolved_node_ids=resolved_ids)


# ── GET /export/markdown ─────────────────────────────────────────────────────

@app.get("/export/markdown")
def export_markdown(user_id: int = Query(..., description="User ID")):
    user = database.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")

    try:
        md_content = export_module.generate_markdown(user_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Export failed: {e}")

    language_slug = user["language"].replace(" ", "_").lower()
    filename = f"codejournal_{language_slug}_user{user_id}.md"

    return StreamingResponse(
        io.BytesIO(md_content.encode("utf-8")),
        media_type="text/markdown",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
