# CodeJournal — Product Requirements Document

---

## 1. Project Overview

### Project Name
**CodeJournal** — AI-Powered Knowledge Graph for Programmers

### One-Line Pitch
A programmer's thinking journal that gets smarter the longer you use it, mapping your knowledge growth as a visual graph where AI finds connections you never noticed.

### Problem Statement
Programmers who learn daily have no system that remembers their entire journey, connects concepts across time, and personalizes challenges based on their specific gaps — not generic difficulty levels. Notes apps are static. AI chatbots forget you every session. Learning platforms push everyone through the same path.

### Solution
CodeJournal maintains a visual knowledge graph where every concept learned becomes a node, every AI-discovered connection becomes a labeled edge, and every assignment targets your weakest understanding. Over weeks, you're looking at your own knowledge mapped, growing, and entirely unique to you.

### Target Audience
- Self-taught programmers
- Computer science students
- Developers learning new languages/frameworks
- Anyone who wants structured, AI-assisted learning tracking

---

## 2. UI/UX Specification

### 2.1 Design Philosophy
**Following nodepad.space aesthetic:**
- Dark mode by default (deep charcoal #0d0d0d to #1a1a1a backgrounds)
- Minimal, clean typography (Inter font family)
- Spacious layouts with purposeful whitespace
- Subtle borders (#2a2a2a) rather than heavy shadows
- Accent color: Electric blue (#3b82f6) for primary actions
- Success: Emerald green (#10b981)
- Error/Conflict: Coral red (#ef4444)
- Warning/Pending: Amber (#f59e0b)

### 2.2 Layout Structure

#### Three-Panel Layout (Main Application)
```
┌─────────────────────────────────────────────────────────────────────┐
│  HEADER BAR (48px height)                                          │
│  Logo | Language Badge | Settings                                  │
├────────────┬───────────────────────────────┬────────────────────────┤
│            │                               │                        │
│  LEFT      │       CENTER                 │   RIGHT               │
│  SIDEBAR   │       CANVAS                  │   PANEL               │
│  (280px)   │       (flexible)              │   (400px)             │
│            │                               │                        │
│  - Journal │   React Flow                  │   - Journal Entry     │
│    Entries │     Knowledge Graph           │     Input             │
│    List    │                               │   - Submit Button     │
│            │   Nodes + Edges               │   - Synthesis         │
│  - Export  │     Visualization             │     Card              │
│    Button  │                               │   - Assignment        │
│            │                               │     Card              │
│            │                               │                        │
└────────────┴───────────────────────────────┴────────────────────────┘
```

#### Screen 1 — Onboarding (First-Time Only)
- Centered modal card (max-width: 520px)
- Single question displayed at a time with smooth fade transition
- Progress indicator at top (3 dots)
- Clean input fields with floating labels

#### Screen 2 — Main Application
- Full viewport height (100vh)
- No scroll on body, individual panels scroll internally
- Keyboard-first navigation support

### 2.3 Component Specifications

#### Nodes (Knowledge Graph)
```
┌────────────────────────────┐
│ ○ [Domain]                 │  ← Tier badge
│ Concept Name               │  ← Node label (bold)
│ Confidence: 85%            │  ← Confidence indicator
└────────────────────────────┘
```

| Node State | Background | Border | Description |
|------------|------------|--------|-------------|
| Normal | #1e1e2e | #3b82f6 (2px) | Blue border, standard concept |
| Conflict | #2e1e1e | #ef4444 (3px) | Red border, contradiction detected |
| Resolved | #1e2e1e | #10b981 (2px) | Green border, assignment completed |
| Pending | #2e2e1e | #f59e0b (2px dashed) | Amber, awaiting user confirmation |

#### Node Sizes by Tier
- **Domain**: 180px × 80px (largest)
- **Concept**: 160px × 70px (medium)
- **Implementation**: 140px × 60px (smallest)

#### Edges (Connections)
| Edge Type | Line Style | Label Position | Color |
|-----------|------------|----------------|-------|
| PREREQUISITE | Solid (3px) | Middle | #8b5cf6 (purple) |
| SIMILARITY | Solid (2px) | Middle | #06b6d4 (cyan) |
| PART_OF | Dashed (2px) | Middle | #f97316 (orange) |
| Pending | Dotted (2px) | End | #f59e0b (amber) |

#### Right Panel — Entry Section
```
┌────────────────────────────────────────┐
│ Today's Journal                        │
│ ┌────────────────────────────────────┐ │
│ │ Write what you learned today...    │ │
│ │ (textarea, min-height: 200px)      │ │
│ └────────────────────────────────────┘ │
│                                        │
│ [Submit Entry]  (primary button)       │
│                                        │
│ ─────────────────────────────────────  │
│                                        │
│ 💡 Synthesis                           │
│ "Today you connected pointer           │
│  arithmetic to array decay..."         │
│                                        │
│ ─────────────────────────────────────  │
│                                        │
│ 📝 Assignment                          │
│ ┌────────────────────────────────────┐ │
│ │ Why does sizeof(arr) in a function │ │
│ │ return pointer size not array size?│ │
│ │ Write a test to demonstrate.       │ │
│ │                                    │ │
│ │ [Mark Complete]                    │ │
│ └────────────────────────────────────┘ │
└────────────────────────────────────────┘
```

#### Left Panel — Journal History
```
┌────────────────────────────────────────┐
│ 📔 CodeJournal        [C] (language)   │
├────────────────────────────────────────┤
│ Today                                  │
│ ● Array decay and pointer confusion   │
├────────────────────────────────────────┤
│ Yesterday                              │
│ ● Struct memory layout edge case       │
│ ● Pointers vs arrays                   │
├────────────────────────────────────────┤
│ Mar 15                                 │
│ ● Dynamic allocation pitfalls          │
├────────────────────────────────────────┤
│ Mar 14                                 │
│ ● Pointer basics and & operator        │
├────────────────────────────────────────┤
│ Mar 13                                 │
│ ● C arrays fundamentals                │
├────────────────────────────────────────┤
│            ... more ...                │
├────────────────────────────────────────┤
│ [📥 Export Markdown]                    │
└────────────────────────────────────────┘
```

### 2.4 Color Palette

| Purpose | Color | Hex Code |
|---------|-------|----------|
| Background (Primary) | Deep Charcoal | #0d0d0d |
| Background (Secondary) | Dark Gray | #1a1a1a |
| Background (Tertiary) | Soft Dark | #1e1e2e |
| Surface/Card | Elevated Dark | #252525 |
| Border (Default) | Subtle Gray | #2a2a2a |
| Border (Hover) | Light Gray | #3a3a3a |
| Text (Primary) | Off-White | #e5e5e5 |
| Text (Secondary) | Muted Gray | #a3a3a3 |
| Text (Tertiary) | Dark Gray | #737373 |
| Accent (Primary) | Electric Blue | #3b82f6 |
| Accent (Hover) | Bright Blue | #60a5fa |
| Success | Emerald | #10b981 |
| Error/Conflict | Coral Red | #ef4444 |
| Warning/Pending | Amber | #f59e0b |
| Edge: Prerequisite | Purple | #8b5cf6 |
| Edge: Similarity | Cyan | #06b6d4 |
| Edge: Part-Of | Orange | #f97316 |

### 2.5 Typography

| Element | Font | Size | Weight |
|---------|------|------|--------|
| Logo/Brand | Inter | 20px | 700 |
| Section Headers | Inter | 16px | 600 |
| Node Labels | Inter | 14px | 500 |
| Body Text | Inter | 14px | 400 |
| Small/Caption | Inter | 12px | 400 |
| Code/Tags | JetBrains Mono | 13px | 400 |

### 2.6 Spacing System
- Base unit: 4px
- Padding (small): 8px
- Padding (medium): 16px
- Padding (large): 24px
- Gap (between elements): 12px
- Border radius (small): 6px
- Border radius (medium): 8px
- Border radius (large): 12px

### 2.7 Animations & Transitions
- Panel transitions: 200ms ease-out
- Node appear: 300ms scale + fade
- Edge draw: 400ms stroke-dashoffset animation
- Button hover: 150ms background-color
- Modal entrance: 250ms scale from 0.95 + fade

---

## 3. Functional Specification

### 3.1 Core Features

#### Feature 1: Onboarding Interview
**Description:** First-time users answer three questions to initialize their knowledge graph.

**Questions:**
1. "What programming language are you learning?"
2. "What do you already know about this language?"
3. "What's one concept that confused you recently?"

**Flow:**
- Display one question at a time with smooth transition
- Language: Dropdown with common languages (C, Python, JavaScript, Rust, Go, Java, C++, TypeScript)
- After submission: Generate starter nodes from responses
- Pre-populate canvas with initial concepts based on existing knowledge

**Output:**
- Initial nodes for known concepts
- First AI-generated assignment
- Knowledge summary initialized

#### Feature 2: Daily Journal Entry
**Description:** Free-form text input for daily learning notes.

**Constraints:**
- No formatting requirements
- Raw text only (the messier, the better for AI signal)
- Minimum 10 characters
- No maximum limit

**Behavior:**
- Submit triggers AI processing pipeline
- Shows loading state during API calls
- Displays results on completion

#### Feature 3: AI Processing Pipeline

**Step 1 — NVIDIA NIM Concept Tagging**
- Input: Raw journal text
- Model: Llama 3.1 70B via NVIDIA NIM
- Output: JSON with three-tier concept tags

```json
{
  "concepts": [
    {
      "tier": "Domain",
      "label": "Systems Programming",
      "confidence": 0.95
    },
    {
      "tier": "Concept",
      "label": "Memory Management",
      "confidence": 0.88
    },
    {
      "tier": "Implementation",
      "label": "malloc",
      "confidence": 0.82
    }
  ]
}
```

**Step 2 — Gemini Pro Synthesis**
- Input: Today's entry + concept tags + knowledge summary
- Model: Gemini Pro
- Output: JSON with edges, synthesis, assignment, updated summary

```json
{
  "new_nodes": [...],
  "new_edges": [
    {
      "source": "node_1",
      "target": "node_2",
      "type": "PREREQUISITE",
      "rationale": "From journal: 'Understanding pointers requires knowing memory addresses first'"
    }
  ],
  "conflicts": [
    {
      "node_id": "node_3",
      "reason": "Day 1 entry said arrays are passed by value, today says passed by reference"
    }
  ],
  "synthesis": "Today you connected pointer arithmetic to array decay, completing your mental model of C memory",
  "assignment": "Write a C function that demonstrates why sizeof(arr) inside a function gives pointer size, not array size. Test with arrays of different sizes.",
  "updated_summary": "User understands C arrays, pointers, and memory allocation. Beginning to grasp relationship between pointers and arrays. Next: function pointers and advanced memory patterns."
}
```

#### Feature 4: Visual Knowledge Canvas
**Technology:** React Flow

**Node Rendering:**
- Custom node component with status-based styling
- Drag to reposition
- Click to select (shows details in tooltip)
- Double-click to edit label (future)

**Edge Rendering:**
- Labeled arrows between nodes
- Hover shows rationale tooltip from journal
- Dotted = pending confirmation
- Solid = confirmed
- Right-click context menu for confirm/sever

**Canvas Controls:**
- Zoom: Mouse wheel / pinch
- Pan: Click + drag on empty space
- Fit view: Button in toolbar
- Minimap: Bottom-right corner

#### Feature 5: Conflict Detection
**Description:** AI detects contradictions between current and past entries.

**Detection Logic:**
- Gemini compares today's entry against knowledge summary
- Identifies semantic contradictions
- Marks conflicting node as red
- Generates resolution assignment

**User Flow:**
1. Red node appears on canvas
2. Assignment card shows in right panel
3. User completes assignment (external work)
4. Clicks "Mark Complete"
5. Node turns green (resolved)
6. Conflict cleared

#### Feature 6: Edge Confirmation
**Description:** New AI-suggested edges require user confirmation.

**States:**
- **Pending** (default for new edges): Dotted amber line
- **Confirmed**: Solid colored line (based on type)
- **Severed**: Edge removed (stored as severed in DB)

**Interaction:**
- Hover edge: Show rationale tooltip
- Click edge: Open confirmation dialog
- "Confirm" → Solid line
- "Sever" → Edge removed

#### Feature 7: Assignment System
**Description:** AI generates targeted practice assignments.

**Assignment Properties:**
- Targets weakest node in graph
- 15-minute average completion time
- External (done in user's own environment)
- Links to related nodes

**Completion Flow:**
- User works on assignment externally
- Returns to app
- Clicks "Mark Complete"
- Related nodes update (green if was conflict)
- Knowledge summary updates

#### Feature 8: Markdown Export
**Description:** Export entire knowledge graph as markdown.

**Output Format:**
```markdown
# CodeJournal Export — [Language]

Generated: [Date]

## Knowledge Summary
[Current summary text]

---

## Concepts Learned

### Domain: Systems Programming
- **Memory Management** (Confidence: 88%)
  - *Connected to:* Pointers (PREREQUISITE), Dynamic Allocation (PART_OF)
  - *First seen:* Day 1
  - *Last updated:* Day 5

### Domain: Data Structures
- **Arrays** (Confidence: 92%)
  - *Connected to:* Pointers (SIMILARITY)
  - *Conflicted with:* Day 3 (resolved)
  - *First seen:* Day 1

---

## Synthesis History

**Day 1:** Started with C fundamentals, learning about arrays and basic memory concepts.

**Day 2:** Connected pointers to array concepts, began understanding reference semantics.

**Day 5:** Today you connected pointer arithmetic to array decay, completing your mental model of C memory.

---

## Assignments Completed

- [x] Write a program demonstrating pointer arithmetic
- [x] Explain why sizeof gives different results in functions vs main
- [x] Create a struct with memory layout diagram
```

**Export Location:** User's downloads folder

---

### 3.2 User Interactions & Flows

#### Flow 1: First-Time User
```
App Open → Onboarding Modal → Question 1 → Answer → Question 2 → Answer → Question 3 → Answer → Submit → Loading → Canvas populated → Main App
```

#### Flow 2: Daily Journal Entry
```
Open App → Type in right panel → Submit → Loading (NIM + Gemini) → Node appears on canvas → Edge draws → Synthesis shows → Assignment shows → User studies assignment
```

#### Flow 3: Edge Confirmation
```
New edge appears (dotted) → Hover to see rationale → Click edge → Dialog: Confirm/Sever → User clicks Confirm → Edge becomes solid
```

#### Flow 4: Conflict Resolution
```
Red node appears → Read assignment → Complete externally → Return to app → Click "Mark Complete" → Node turns green → Conflict resolved
```

#### Flow 5: Export
```
Click "Export Markdown" → Backend generates file → File downloads → Open in Obsidian
```

### 3.3 Data Flow Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        FRONTEND (React)                        │
│  ┌──────────┐  ┌────────────┐  ┌──────────────┐               │
│  │ Sidebar  │  │   Canvas   │  │ Entry Panel  │               │
│  │(Journal  │  │(React Flow)│  │(Input +      │               │
│  │  List)   │  │  Nodes/    │  │ Results)     │               │
│  └────┬─────┘  │   Edges    │  └──────┬───────┘               │
│       │        └─────┬──────┘         │                        │
│       └──────────────┴────────────────┘                        │
│                         │ API Calls                             │
└─────────────────────────┼───────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────────┐
│                     BACKEND (FastAPI)                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐     │
│  │ /onboard     │  │ /journal     │  │ /graph           │     │
│  │ /export      │  │ /assignment  │  │ /edge/confirm    │     │
│  └──────┬───────┘  └──────┬───────┘  └────────┬─────────┘     │
│         │                │                   │                │
│         ▼                ▼                   ▼                │
│  ┌────────────────────────────────────────────────────────┐    │
│  │                   DATABASE (SQLite)                    │    │
│  │  users | journal_entries | nodes | edges | assignments│    │
│  └────────────────────────────────────────────────────────┘    │
│                              │                                  │
│         ┌────────────────────┼────────────────────┐            │
│         ▼                    ▼                    ▼            │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────────┐   │
│  │NVIDIA NIM   │    │Gemini Pro   │    │Knowledge Summary│   │
│  │(Llama 3.1)  │    │             │    │(Rolling State)   │   │
│  └─────────────┘    └─────────────┘    └─────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

### 3.4 API Endpoints

| Method | Endpoint | Input | Output |
|--------|----------|-------|--------|
| POST | `/onboard` | `{language, existing_knowledge, recent_confusion}` | `{starter_nodes, starter_edges, first_assignment, initial_summary}` |
| POST | `/journal` | `{raw_text}` | `{new_nodes, new_edges, conflicts, synthesis, assignment, updated_summary}` |
| GET | `/graph` | — | `{nodes: [], edges: []}` |
| POST | `/edge/confirm` | `{edge_id}` | `{status: "confirmed"}` |
| POST | `/edge/sever` | `{edge_id}` | `{status: "severed"}` |
| POST | `/assignment/complete` | `{assignment_id}` | `{node_status_updated, summary_updated}` |
| GET | `/export/markdown` | — | `{file: markdown_content}` |
| GET | `/journal/entries` | — | `{entries: [{id, raw_text, created_at}, ...]}` |

### 3.5 Database Schema

```sql
-- Users table (single user for MVP)
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    language TEXT NOT NULL,
    knowledge_summary TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Journal entries
CREATE TABLE journal_entries (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    raw_text TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Knowledge nodes
CREATE TABLE nodes (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    label TEXT NOT NULL,
    tier TEXT CHECK(tier IN ('Domain', 'Concept', 'Implementation')),
    confidence REAL DEFAULT 0.5,
    status TEXT DEFAULT 'normal' CHECK(status IN ('normal', 'conflict', 'resolved', 'pending')),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Knowledge edges
CREATE TABLE edges (
    id INTEGER PRIMARY KEY,
    source_node_id INTEGER,
    target_node_id INTEGER,
    type TEXT CHECK(type IN ('PREREQUISITE', 'SIMILARITY', 'PART_OF')),
    rationale TEXT,
    status TEXT DEFAULT 'pending' CHECK(status IN ('pending', 'confirmed', 'severed')),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (source_node_id) REFERENCES nodes(id),
    FOREIGN KEY (target_node_id) REFERENCES nodes(id)
);

-- Assignments
CREATE TABLE assignments (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    text TEXT NOT NULL,
    related_node_ids TEXT, -- JSON array
    status TEXT DEFAULT 'pending' CHECK(status IN ('pending', 'completed')),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### 3.6 Edge Cases

| Scenario | Handling |
|----------|----------|
| Very short journal entry (< 10 chars) | Show validation error, require minimum length |
| Very long journal entry (> 5000 chars) | Truncate to 5000, notify user |
| AI returns malformed JSON | Retry once, fallback to error message |
| API key missing | Show configuration prompt, prevent submission |
| No internet connection | Show offline message, disable submit |
| Canvas with 100+ nodes | Enable minimap, suggest filtering |
| Duplicate concept detected | Merge into existing node, update confidence |
| First entry after onboarding | Same flow, no special handling needed |

---

## 4. Acceptance Criteria

### 4.1 Definition of Done

The project is **ready to present** when these eight things work:

- [ ] Onboarding interview populates starter nodes
- [ ] Journal entry submission creates new nodes on canvas
- [ ] Edges appear between connected nodes with type labels
- [ ] Hovering an edge shows rationale tooltip
- [ ] Conflict node turns red automatically
- [ ] "Mark Complete" turns conflict node green
- [ ] Synthesis sentence appears after every submission
- [ ] Assignment appears after every submission
- [ ] Export button downloads a real markdown file

### 4.2 Visual Checkpoints

| Checkpoint | Verification |
|------------|--------------|
| Dark theme applied | Background #0d0d0d, text #e5e5e5 |
| Three-panel layout | Sidebar (280px) + Canvas + Entry (400px) |
| Node colors correct | Normal: blue, Conflict: red, Resolved: green, Pending: amber |
| Edge labels visible | Type label displayed on each edge |
| Responsive canvas | Zoom/pan works, minimap visible |
| Onboarding modal | Centered, one question at a time |
| Export format | Valid markdown, opens in Obsidian |

### 4.3 Performance Criteria

| Metric | Target |
|--------|--------|
| Initial load | < 3 seconds |
| Journal submission to display | < 5 seconds (AI processing) |
| Canvas with 50 nodes | Smooth pan/zoom (60fps) |
| Export generation | < 2 seconds |

---

## 5. Tech Stack

| Layer | Technology | Rationale |
|-------|------------|-----------|
| Frontend | React + Vite | Fast dev, industry standard |
| Canvas | React Flow | Node/edge visualization |
| Styling | Tailwind CSS | Rapid styling, dark mode |
| Backend | FastAPI (Python) | AI-friendly, fast |
| Database | SQLite | Zero-setup, file-based |
| AI Tagging | NVIDIA NIM (Llama 3.1 70B) | Concept extraction |
| AI Synthesis | Gemini Pro | Edge detection, assignment |
| Export | Python Markdown | Built-in library |

---

## 6. Roadmap (Post-Hackathon)

| Feature | Description |
|---------|-------------|
| Spaced Repetition | Assignments resurface based on learning interval |
| Multi-Language Support | Same journal, multiple programming languages |
| Team Mode | Share graph with mentor for annotation |
| Voice Journaling | Whisper transcription for voice input |
| Mobile App | iOS/Android for on-the-go journaling |

---

## 7. Competition Differentiation

| Competitor | CodeJournal Advantage |
|------------|----------------------|
| Obsidian | AI finds connections you didn't see, not just links you make |
| Roam Research | Personalized assignments based on your specific gaps |
| Traditional Flashcards | Visual graph shows entire knowledge ecosystem |
| ChatGPT | Remembers your entire learning journey, not just this session |

---

## 8. One-Liner Answers (For Evaluators)

**"Why not just use ChatGPT?"**
Claude is a brilliant stranger you meet every day with no memory of you. We built the memory, the structure, and the rhythm that makes it a relationship.

**"What's novel about this?"**
Every other AI tool knows what you tell it right now. Ours knows what you've been thinking for weeks and finds connections you didn't see yourself.

**"Who is this for?"**
People who already love learning and just needed somewhere that thinks back.

**"What happens when I stop using it?"**
You export your entire knowledge graph as a markdown file that works in Obsidian forever. The app gives you something permanent even if you leave.

**"How is this personalized?"**
The assignments, synthesis, and export document are generated entirely from your specific confusions and discoveries. No two students ever get the same output.

**"Can this scale?"**
Incremental synthesis means AI cost stays flat regardless of how long you've been using it. Day 1 and Day 100 cost the same per entry.

---

*Document Version: 1.0*
*Created: May 2026*
*Following nodepad.space UI/UX Philosophy*