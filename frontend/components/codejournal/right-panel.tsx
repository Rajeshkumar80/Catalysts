"use client"

import type { AIResponse } from "./main-app"

interface RightPanelProps {
  aiResponse: AIResponse
  onAcknowledgeConflict: () => void
  onMarkComplete: () => void
}

export function RightPanel({ aiResponse, onAcknowledgeConflict, onMarkComplete }: RightPanelProps) {
  const hasContent = aiResponse.synthesis || aiResponse.assignment || aiResponse.conflict

  return (
    <div className="w-[260px] border-l border-[#111] flex flex-col h-full">
      <div className="p-4 flex-1 overflow-auto">
        <h2 className="text-[9px] uppercase tracking-[0.14em] text-[#333] mb-4">
          AI RESPONSE
        </h2>
        
        {!hasContent ? (
          <div className="h-full flex items-center justify-center">
            <span className="text-[11px] text-[#222] text-center">
              submit an entry to see synthesis
            </span>
          </div>
        ) : (
          <div className="space-y-4">
            {aiResponse.synthesis && (
              <div className="border-l-2 border-[#00e676] bg-[#050505] rounded-r-sm p-3">
                <h3 className="text-[9px] uppercase tracking-[0.14em] text-[#00e676] mb-2">
                  SYNTHESIS
                </h3>
                <p className="text-[11px] text-[#888] leading-relaxed font-light">
                  {aiResponse.synthesis}
                </p>
              </div>
            )}
            
            {aiResponse.assignment && (
              <div className="border-l-2 border-[#00bcd4] bg-[#050505] rounded-r-sm p-3">
                <h3 className="text-[9px] uppercase tracking-[0.14em] text-[#00bcd4] mb-2">
                  ASSIGNMENT
                </h3>
                <p className="text-[11px] text-[#888] leading-relaxed font-light mb-3">
                  {aiResponse.assignment}
                </p>
                <button
                  onClick={onMarkComplete}
                  className="text-[9px] uppercase tracking-[0.14em] text-[#00bcd4] hover:text-[#4dd0e1] transition-colors"
                >
                  mark complete →
                </button>
              </div>
            )}
            
            {aiResponse.conflict && (
              <div className="border-l-2 border-[#ff4444] bg-[#050505] rounded-r-sm p-3">
                <h3 className="text-[9px] uppercase tracking-[0.14em] text-[#ff4444] mb-2">
                  CONFLICT
                </h3>
                <p className="text-[11px] text-[#888] leading-relaxed font-light mb-3">
                  {aiResponse.conflict}
                </p>
                <button
                  onClick={onAcknowledgeConflict}
                  className="text-[9px] uppercase tracking-[0.14em] text-[#ff4444] hover:text-[#ff6666] transition-colors"
                >
                  acknowledge →
                </button>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  )
}
