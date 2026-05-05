import sqlite3
import os
from typing import List, Optional, Dict, Any
from dotenv import load_dotenv

load_dotenv()

DATABASE_PATH = os.getenv("DATABASE_PATH", "./codejournal.db")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def init_db():
    """Create all tables if they don't exist."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language TEXT NOT NULL,
            knowledge_summary TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS journal_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            raw_text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS nodes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            label TEXT NOT NULL,
            tier TEXT NOT NULL,
            status TEXT DEFAULT 'normal',
            confidence REAL DEFAULT 0.5,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS edges (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_node_id INTEGER NOT NULL,
            target_node_id INTEGER NOT NULL,
            type TEXT NOT NULL,
            rationale TEXT,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            text TEXT NOT NULL,
            related_node_ids TEXT,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    conn.commit()
    conn.close()


# ── Users ────────────────────────────────────────────────────────────────────

def create_user(language: str) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (language, knowledge_summary) VALUES (?, ?)",
        (language, "")
    )
    conn.commit()
    user_id = cursor.lastrowid
    conn.close()
    return user_id


def get_user(user_id: int) -> Optional[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def update_knowledge_summary(user_id: int, summary: str):
    conn = get_connection()
    conn.execute(
        "UPDATE users SET knowledge_summary = ? WHERE id = ?",
        (summary, user_id)
    )
    conn.commit()
    conn.close()


# ── Journal entries ──────────────────────────────────────────────────────────

def save_journal_entry(user_id: int, raw_text: str) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO journal_entries (user_id, raw_text) VALUES (?, ?)",
        (user_id, raw_text)
    )
    conn.commit()
    entry_id = cursor.lastrowid
    conn.close()
    return entry_id


def get_journal_entries(user_id: int) -> List[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM journal_entries WHERE user_id = ? ORDER BY created_at ASC",
        (user_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]


# ── Nodes ────────────────────────────────────────────────────────────────────

def save_node(user_id: int, label: str, tier: str, confidence: float = 0.5) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO nodes (user_id, label, tier, status, confidence) VALUES (?, ?, ?, 'normal', ?)",
        (user_id, label, tier, confidence)
    )
    conn.commit()
    node_id = cursor.lastrowid
    conn.close()
    return node_id


def get_nodes(user_id: int) -> List[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM nodes WHERE user_id = ? ORDER BY created_at ASC",
        (user_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_node_by_label(user_id: int, label: str) -> Optional[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM nodes WHERE user_id = ? AND LOWER(label) = LOWER(?)",
        (user_id, label)
    )
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def set_node_status(node_id: int, status: str):
    conn = get_connection()
    conn.execute(
        "UPDATE nodes SET status = ? WHERE id = ?",
        (status, node_id)
    )
    conn.commit()
    conn.close()


def get_nodes_by_ids(node_ids: List[int]) -> List[Dict[str, Any]]:
    if not node_ids:
        return []
    conn = get_connection()
    cursor = conn.cursor()
    placeholders = ",".join("?" * len(node_ids))
    cursor.execute(
        f"SELECT * FROM nodes WHERE id IN ({placeholders})",
        node_ids
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]


# ── Edges ────────────────────────────────────────────────────────────────────

def save_edge(source_node_id: int, target_node_id: int, edge_type: str, rationale: str) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO edges (source_node_id, target_node_id, type, rationale, status) VALUES (?, ?, ?, ?, 'pending')",
        (source_node_id, target_node_id, edge_type, rationale)
    )
    conn.commit()
    edge_id = cursor.lastrowid
    conn.close()
    return edge_id


def get_edges_for_user(user_id: int) -> List[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.*
        FROM edges e
        JOIN nodes n ON (e.source_node_id = n.id OR e.target_node_id = n.id)
        WHERE n.user_id = ?
        GROUP BY e.id
        ORDER BY e.created_at ASC
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_confirmed_edges_for_user(user_id: int) -> List[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.*
        FROM edges e
        JOIN nodes n ON (e.source_node_id = n.id OR e.target_node_id = n.id)
        WHERE n.user_id = ? AND e.status = 'confirmed'
        GROUP BY e.id
        ORDER BY e.created_at ASC
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def update_edge_status(edge_id: int, status: str):
    conn = get_connection()
    conn.execute(
        "UPDATE edges SET status = ? WHERE id = ?",
        (status, edge_id)
    )
    conn.commit()
    conn.close()


# ── Assignments ──────────────────────────────────────────────────────────────

def save_assignment(user_id: int, text: str, related_node_ids: List[int]) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    related_str = ",".join(str(i) for i in related_node_ids) if related_node_ids else ""
    cursor.execute(
        "INSERT INTO assignments (user_id, text, related_node_ids, status) VALUES (?, ?, ?, 'pending')",
        (user_id, text, related_str)
    )
    conn.commit()
    assignment_id = cursor.lastrowid
    conn.close()
    return assignment_id


def get_assignment(assignment_id: int) -> Optional[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM assignments WHERE id = ?", (assignment_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def get_assignments(user_id: int) -> List[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM assignments WHERE user_id = ? ORDER BY created_at ASC",
        (user_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def complete_assignment(assignment_id: int):
    conn = get_connection()
    conn.execute(
        "UPDATE assignments SET status = 'completed' WHERE id = ?",
        (assignment_id,)
    )
    conn.commit()
    conn.close()
