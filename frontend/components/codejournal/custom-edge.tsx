"use client"

import { memo, useState } from "react"
import { BaseEdge, EdgeLabelRenderer, getBezierPath, type EdgeProps } from "@xyflow/react"

const EDGE_RATIONALES: Record<string, string> = {
  "PREREQUISITE": "Understanding this concept requires knowledge of the source concept first.",
  "SIMILARITY": "These concepts share underlying principles or patterns.",
  "PART_OF": "The target concept is a component or aspect of the source concept.",
}

function CustomEdgeComponent({
  id,
  sourceX,
  sourceY,
  targetX,
  targetY,
  sourcePosition,
  targetPosition,
  label,
  className,
}: EdgeProps) {
  const [showTooltip, setShowTooltip] = useState(false)
  
  const [edgePath, labelX, labelY] = getBezierPath({
    sourceX,
    sourceY,
    sourcePosition,
    targetX,
    targetY,
    targetPosition,
  })

  const isPending = className === "pending"
  const labelStr = typeof label === "string" ? label : ""
  const rationale = EDGE_RATIONALES[labelStr] || "Connection between concepts."

  return (
    <>
      <BaseEdge
        id={id}
        path={edgePath}
        style={{
          stroke: "#333",
          strokeWidth: 1,
          strokeDasharray: isPending ? "5 5" : "none",
        }}
      />
      <EdgeLabelRenderer>
        <div
          style={{
            position: "absolute",
            transform: `translate(-50%, -50%) translate(${labelX}px,${labelY}px)`,
            pointerEvents: "all",
          }}
          className="relative"
          onMouseEnter={() => setShowTooltip(true)}
          onMouseLeave={() => setShowTooltip(false)}
        >
          <div className="px-2 py-1 bg-black border border-[#111] rounded text-[8px] uppercase tracking-[0.1em] text-[#444] cursor-pointer hover:text-[#666] transition-colors">
            {label}
            {isPending && <span className="ml-1 text-[#333]">?</span>}
          </div>
          
          {showTooltip && (
            <div className="absolute bottom-full left-1/2 -translate-x-1/2 mb-2 w-48 p-2 bg-[#0a0a0a] border border-[#111] rounded text-[10px] text-[#666] z-50">
              {rationale}
              {isPending && (
                <div className="mt-2 text-[8px] text-[#444]">
                  Click to confirm · Right-click to sever
                </div>
              )}
            </div>
          )}
        </div>
      </EdgeLabelRenderer>
    </>
  )
}

export const CustomEdge = memo(CustomEdgeComponent)
