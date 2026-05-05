"use client"

import { memo } from "react"
import { Handle, Position, type NodeProps } from "@xyflow/react"
import type { KnowledgeNodeData, NodeType } from "./main-app"

const NODE_COLORS: Record<NodeType, string> = {
  "CONCEPT": "#7c6af5",
  "EDGE CASE": "#f5a623",
  "SYNTHESIS": "#00e676",
  "CONFLICT": "#ff4444",
  "ASSIGNMENT": "#00bcd4",
  "RESOLVED": "#1a5c3a",
}

function KnowledgeNodeComponent({ data }: NodeProps<KnowledgeNodeData>) {
  const color = NODE_COLORS[data.type]
  const isConflict = data.type === "CONFLICT"
  const isResolved = data.type === "RESOLVED"

  return (
    <>
      <Handle type="target" position={Position.Top} className="!bg-[#333] !border-0 !w-2 !h-2" />
      <div
        className={`
          bg-black border border-[#111] rounded-md px-4 py-3 min-w-[140px]
          ${isConflict ? "pulse-conflict" : ""}
          ${isResolved ? "opacity-50" : ""}
        `}
        style={{
          borderLeftWidth: "3px",
          borderLeftColor: color,
        }}
      >
        <p className="text-[11px] text-[#ccc] font-medium mb-1">
          {data.label}
        </p>
        <span 
          className="text-[8px] uppercase tracking-[0.1em]"
          style={{ color: isResolved ? "#1a5c3a" : color }}
        >
          {data.type} · T{data.tier}
        </span>
      </div>
      <Handle type="source" position={Position.Bottom} className="!bg-[#333] !border-0 !w-2 !h-2" />
    </>
  )
}

export const KnowledgeNode = memo(KnowledgeNodeComponent)
