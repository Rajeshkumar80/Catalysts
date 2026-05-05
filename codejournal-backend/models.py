from pydantic import BaseModel
from typing import List, Optional


# ── Request models ──────────────────────────────────────────────────────────

class OnboardRequest(BaseModel):
    language: str
    existing_knowledge: str
    recent_confusion: str


class JournalRequest(BaseModel):
    user_id: int
    raw_text: str


class EdgeActionRequest(BaseModel):
    edge_id: int


class AssignmentCompleteRequest(BaseModel):
    assignment_id: int


# ── Shared sub-models ────────────────────────────────────────────────────────

class NodeOut(BaseModel):
    id: int
    label: str
    tier: str
    status: str
    confidence: float


class EdgeOut(BaseModel):
    id: int
    source_node_id: int
    target_node_id: int
    type: str
    rationale: Optional[str] = None
    status: str


class AssignmentOut(BaseModel):
    id: int
    text: str


class ConflictOut(BaseModel):
    node_label: str
    reason: str


# ── Response models ──────────────────────────────────────────────────────────

class OnboardResponse(BaseModel):
    user_id: int
    nodes: List[NodeOut]
    assignment: str


class JournalResponse(BaseModel):
    new_nodes: List[NodeOut]
    new_edges: List[EdgeOut]
    synthesis: str
    assignment: AssignmentOut
    conflicts: List[ConflictOut]


class GraphResponse(BaseModel):
    nodes: List[NodeOut]
    edges: List[EdgeOut]


class SuccessResponse(BaseModel):
    success: bool


class AssignmentCompleteResponse(BaseModel):
    success: bool
    resolved_node_ids: List[int]
