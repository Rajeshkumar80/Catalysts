"use client"

import { useState, useCallback, useMemo } from "react"
import {
  ReactFlow,
  Background,
  useNodesState,
  useEdgesState,
  addEdge,
  Connection,
  MarkerType,
  Node,
  Edge,
} from "@xyflow/react"
import "@xyflow/react/dist/style.css"
import { LeftPanel } from "./left-panel"
import { RightPanel } from "./right-panel"
import { TopNav } from "./top-nav"
import { EntryBar } from "./entry-bar"
import { KnowledgeNode } from "./knowledge-node"
import { CustomEdge } from "./custom-edge"

export type NodeType = "CONCEPT" | "EDGE CASE" | "SYNTHESIS" | "CONFLICT" | "ASSIGNMENT" | "RESOLVED"

export interface JournalEntry {
  id: string
  day: number
  concept: string
  content: string
  timestamp: Date
}

export interface KnowledgeNodeData {
  id: string
  label: string
  type: NodeType
  tier: number
  day: number
}

export interface AIResponse {
  synthesis: string | null
  assignment: string | null
  conflict: string | null
}

interface MainAppProps {
  initialData: {
    language: string
    existingKnowledge: string
    recentConfusion: string
  }
}

const NODE_COLORS: Record<NodeType, string> = {
  "CONCEPT": "#7c6af5",
  "EDGE CASE": "#f5a623",
  "SYNTHESIS": "#00e676",
  "CONFLICT": "#ff4444",
  "ASSIGNMENT": "#00bcd4",
  "RESOLVED": "#1a5c3a",
}

// Initial nodes based on 5 days of C learning
const initialNodes: Node<KnowledgeNodeData>[] = [
  { id: "1", type: "knowledge", position: { x: 100, y: 150 }, data: { id: "1", label: "Arrays", type: "CONCEPT", tier: 1, day: 1 } },
  { id: "2", type: "knowledge", position: { x: 350, y: 100 }, data: { id: "2", label: "Pointers", type: "CONCEPT", tier: 2, day: 2 } },
  { id: "3", type: "knowledge", position: { x: 600, y: 150 }, data: { id: "3", label: "Structs", type: "CONCEPT", tier: 2, day: 3 } },
  { id: "4", type: "knowledge", position: { x: 350, y: 280 }, data: { id: "4", label: "Dynamic Memory", type: "CONCEPT", tier: 3, day: 4 } },
  { id: "5", type: "knowledge", position: { x: 100, y: 350 }, data: { id: "5", label: "Pointer Arithmetic", type: "CONCEPT", tier: 3, day: 5 } },
  { id: "6", type: "knowledge", position: { x: 600, y: 350 }, data: { id: "6", label: "Memory Leaks", type: "CONFLICT", tier: 4, day: 5 } },
  { id: "7", type: "knowledge", position: { x: 350, y: 450 }, data: { id: "7", label: "Array Decay", type: "RESOLVED", tier: 2, day: 3 } },
]

const initialEdges: Edge[] = [
  { id: "e1-2", source: "1", target: "2", label: "PREREQUISITE", type: "custom", markerEnd: { type: MarkerType.ArrowClosed, color: "#333" } },
  { id: "e2-4", source: "2", target: "4", label: "PREREQUISITE", type: "custom", markerEnd: { type: MarkerType.ArrowClosed, color: "#333" } },
  { id: "e1-5", source: "1", target: "5", label: "SIMILARITY", type: "custom", markerEnd: { type: MarkerType.ArrowClosed, color: "#333" } },
  { id: "e2-5", source: "2", target: "5", label: "PART_OF", type: "custom", markerEnd: { type: MarkerType.ArrowClosed, color: "#333" } },
  { id: "e3-4", source: "3", target: "4", label: "SIMILARITY", type: "custom", markerEnd: { type: MarkerType.ArrowClosed, color: "#333" } },
  { id: "e4-6", source: "4", target: "6", label: "PREREQUISITE", type: "custom", className: "pending", markerEnd: { type: MarkerType.ArrowClosed, color: "#333" } },
  { id: "e1-7", source: "1", target: "7", label: "PART_OF", type: "custom", markerEnd: { type: MarkerType.ArrowClosed, color: "#333" } },
  { id: "e2-7", source: "2", target: "7", label: "SIMILARITY", type: "custom", markerEnd: { type: MarkerType.ArrowClosed, color: "#333" } },
]

const initialEntries: JournalEntry[] = [
  { id: "1", day: 1, concept: "Arrays", content: "Started learning about arrays in C. They're fixed-size collections of elements stored contiguously in memory.", timestamp: new Date(Date.now() - 4 * 24 * 60 * 60 * 1000) },
  { id: "2", day: 2, concept: "Pointers", content: "Pointers are variables that store memory addresses. The * operator dereferences them.", timestamp: new Date(Date.now() - 3 * 24 * 60 * 60 * 1000) },
  { id: "3", day: 3, concept: "Structs", content: "Structs let me group related data together. Used typedef to create cleaner type names.", timestamp: new Date(Date.now() - 2 * 24 * 60 * 60 * 1000) },
  { id: "4", day: 4, concept: "Dynamic Memory", content: "malloc() allocates memory on the heap. Must remember to free() it later.", timestamp: new Date(Date.now() - 1 * 24 * 60 * 60 * 1000) },
  { id: "5", day: 5, concept: "Pointer Arithmetic", content: "Adding to a pointer moves it by sizeof(type) bytes. arr[i] is equivalent to *(arr + i).", timestamp: new Date() },
]

export function MainApp({ initialData }: MainAppProps) {
  const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes)
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges)
  const [entries, setEntries] = useState<JournalEntry[]>(initialEntries)
  const [activeEntryId, setActiveEntryId] = useState<string>("5")
  const [aiResponse, setAiResponse] = useState<AIResponse>({
    synthesis: "Your understanding of pointer arithmetic builds directly on the array indexing concepts from Day 1 — both use contiguous memory access patterns.",
    assignment: "Write a function that reverses an array in-place using only pointer arithmetic (no index notation).",
    conflict: "You mentioned malloc() returns void* which can be used directly, but earlier you noted C requires explicit casts — which is correct for your compiler?",
  })

  const nodeTypes = useMemo(() => ({ knowledge: KnowledgeNode }), [])
  const edgeTypes = useMemo(() => ({ custom: CustomEdge }), [])

  const onConnect = useCallback(
    (params: Connection) => setEdges((eds) => addEdge({ ...params, type: "custom" }, eds)),
    [setEdges]
  )

  const handleNewEntry = () => {
    const newDay = entries.length + 1
    const newEntry: JournalEntry = {
      id: String(Date.now()),
      day: newDay,
      concept: "New Concept",
      content: "",
      timestamp: new Date(),
    }
    setEntries([...entries, newEntry])
    setActiveEntryId(newEntry.id)
  }

  const handleSubmitEntry = (content: string) => {
    if (!content.trim()) return
    
    // Update active entry with content
    setEntries(entries.map(e => 
      e.id === activeEntryId 
        ? { ...e, content } 
        : e
    ))

    // Simulate AI response
    setAiResponse({
      synthesis: "Your exploration connects to your earlier work on memory management, showing progression in understanding low-level C concepts.",
      assignment: "Implement a linked list using structs and dynamic memory allocation.",
      conflict: null,
    })
  }

  const handleEdgeClick = (edgeId: string) => {
    // Toggle edge from pending to confirmed
    setEdges(edges.map(e => 
      e.id === edgeId 
        ? { ...e, className: e.className === "pending" ? "" : e.className }
        : e
    ))
  }

  const handleEdgeContextMenu = (e: React.MouseEvent, edgeId: string) => {
    e.preventDefault()
    // Remove edge on right click
    setEdges(edges.filter(edge => edge.id !== edgeId))
  }

  const handleAcknowledgeConflict = () => {
    setAiResponse({ ...aiResponse, conflict: null })
  }

  const handleMarkComplete = () => {
    setAiResponse({ ...aiResponse, assignment: null })
  }

  return (
    <div className="h-screen w-screen bg-black flex flex-col overflow-hidden">
      <TopNav language={initialData.language} dayNumber={entries.length} />
      
      <div className="flex-1 flex min-h-0">
        <LeftPanel
          entries={entries}
          activeEntryId={activeEntryId}
          onEntrySelect={setActiveEntryId}
          onNewEntry={handleNewEntry}
        />
        
        <div className="flex-1 relative">
          {nodes.length === 0 ? (
            <div className="absolute inset-0 flex items-center justify-center">
              <span className="text-[11px] text-[#222] uppercase tracking-[0.3em]">
                your knowledge graph grows here
              </span>
            </div>
          ) : (
            <>
              <div className="absolute inset-0 flex items-center justify-center pointer-events-none z-0">
                <span className="text-[11px] text-[#111] uppercase tracking-[0.3em]">
                  K N O W L E D G E &nbsp; C A N V A S
                </span>
              </div>
              <ReactFlow
                nodes={nodes}
                edges={edges}
                onNodesChange={onNodesChange}
                onEdgesChange={onEdgesChange}
                onConnect={onConnect}
                nodeTypes={nodeTypes}
                edgeTypes={edgeTypes}
                onEdgeClick={(_, edge) => handleEdgeClick(edge.id)}
                onEdgeContextMenu={(e, edge) => handleEdgeContextMenu(e, edge.id)}
                fitView
                fitViewOptions={{ padding: 0.3 }}
                proOptions={{ hideAttribution: true }}
                className="!bg-black"
              >
                <Background color="#0a0a0a" gap={40} />
              </ReactFlow>
            </>
          )}
        </div>
        
        <RightPanel
          aiResponse={aiResponse}
          onAcknowledgeConflict={handleAcknowledgeConflict}
          onMarkComplete={handleMarkComplete}
        />
      </div>
      
      <EntryBar onSubmit={handleSubmitEntry} />
    </div>
  )
}
