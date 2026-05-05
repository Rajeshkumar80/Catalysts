"use client"

import type { JournalEntry } from "./main-app"
import { Settings } from "lucide-react"

interface LeftPanelProps {
  entries: JournalEntry[]
  activeEntryId: string
  onEntrySelect: (id: string) => void
  onNewEntry: () => void
}

export function LeftPanel({ entries, activeEntryId, onEntrySelect, onNewEntry }: LeftPanelProps) {
  return (
    <div className="w-[200px] border-r border-[#111] flex flex-col h-full">
      <div className="p-4 flex-1 overflow-auto">
        <h2 className="text-[9px] uppercase tracking-[0.14em] text-[#333] mb-4">
          JOURNAL
        </h2>
        
        <div className="space-y-1">
          {entries.map((entry) => (
            <button
              key={entry.id}
              onClick={() => onEntrySelect(entry.id)}
              className={`w-full text-left px-3 py-2 rounded-sm transition-colors group ${
                entry.id === activeEntryId 
                  ? "border-l-2 border-[#00e676] bg-[#050505]" 
                  : "border-l-2 border-transparent hover:bg-[#050505]"
              }`}
            >
              <span className="text-[9px] text-[#333] uppercase tracking-wide">
                DAY {entry.day}
              </span>
              <p className={`text-[11px] mt-0.5 truncate ${
                entry.id === activeEntryId ? "text-[#ccc]" : "text-[#666]"
              }`}>
                {entry.concept}
              </p>
            </button>
          ))}
        </div>
      </div>
      
      <div className="p-4 border-t border-[#111] space-y-3">
        <button
          onClick={onNewEntry}
          className="w-full bg-[#00e676] text-black text-[9px] uppercase tracking-[0.14em] py-2.5 rounded-sm hover:bg-[#00ff88] transition-colors font-medium"
        >
          NEW ENTRY +
        </button>
        
        <button className="w-full text-[9px] uppercase tracking-[0.14em] text-[#333] hover:text-[#666] transition-colors text-left">
          Export .md ↓
        </button>
        
        <button className="w-full text-[9px] uppercase tracking-[0.14em] text-[#333] hover:text-[#666] transition-colors text-left flex items-center gap-1.5">
          <Settings className="w-3 h-3" />
          Settings
        </button>
      </div>
    </div>
  )
}
