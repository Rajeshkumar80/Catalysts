from typing import Dict, Any
import database


def generate_markdown(user_id: int) -> str:
    user = database.get_user(user_id)
    if not user:
        raise ValueError(f"User {user_id} not found")

    language = user["language"]
    knowledge_summary = user["knowledge_summary"] or "_No summary yet._"

    nodes = database.get_nodes(user_id)
    confirmed_edges = database.get_confirmed_edges_for_user(user_id)
    entries = database.get_journal_entries(user_id)
    assignments = database.get_assignments(user_id)

    lines = []

    # Title
    lines.append(f"# My {language} Knowledge — CodeJournal Export\n")

    # Knowledge Summary
    lines.append("## Knowledge Summary\n")
    lines.append(f"{knowledge_summary}\n")

    # Concepts Learned
    lines.append("## Concepts Learned\n")
    if nodes:
        for node in nodes:
            wiki_label = f"[[{node['label']}]]"
            date = node["created_at"]
            tier = node["tier"]
            status = node["status"]
            lines.append(f"- {wiki_label} | Tier: {tier} | Status: {status} | Added: {date}")
    else:
        lines.append("_No concepts recorded yet._")
    lines.append("")

    # Connections Found
    lines.append("## Connections Found\n")
    if confirmed_edges:
        # Build a label lookup for node ids
        all_nodes = {n["id"]: n["label"] for n in nodes}
        for edge in confirmed_edges:
            src_label = all_nodes.get(edge["source_node_id"], f"node_{edge['source_node_id']}")
            tgt_label = all_nodes.get(edge["target_node_id"], f"node_{edge['target_node_id']}")
            edge_type = edge["type"]
            rationale = edge["rationale"] or ""
            lines.append(f"- [[{src_label}]] —{edge_type}→ [[{tgt_label}]]: {rationale}")
    else:
        lines.append("_No confirmed connections yet._")
    lines.append("")

    # Journal Entries
    lines.append("## Journal Entries\n")
    if entries:
        for entry in entries:
            lines.append(f"### Entry — {entry['created_at']}\n")
            lines.append(f"{entry['raw_text']}\n")
    else:
        lines.append("_No journal entries yet._")
    lines.append("")

    # Assignments
    lines.append("## Assignments\n")
    if assignments:
        for assignment in assignments:
            status_icon = "✅" if assignment["status"] == "completed" else "⏳"
            lines.append(f"- {status_icon} [{assignment['status'].upper()}] {assignment['text']} _(created: {assignment['created_at']})_")
    else:
        lines.append("_No assignments yet._")
    lines.append("")

    return "\n".join(lines)
