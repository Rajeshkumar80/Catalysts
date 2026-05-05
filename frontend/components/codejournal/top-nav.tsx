"use client"

interface TopNavProps {
  language: string
  dayNumber: number
}

export function TopNav({ language, dayNumber }: TopNavProps) {
  return (
    <header className="h-12 border-b border-[#111] flex items-center justify-between px-4">
      <div className="flex items-center gap-3">
        <div className="flex items-center gap-1">
          <div className="w-2.5 h-2.5 rounded-sm bg-[#00e676]" />
          <div className="w-2.5 h-2.5 rounded-sm bg-[#00e676]/60" />
          <div className="w-2.5 h-2.5 rounded-sm bg-[#00e676]/30" />
        </div>
        <span className="text-[11px] text-[#666]">codejournal</span>
        <span className="text-[#222]">/</span>
        <span className="text-[11px] text-[#888]">{language}</span>
        <span className="text-[#222]">·</span>
        <span className="text-[11px] text-[#444]">day {dayNumber}</span>
      </div>
      
      <div className="flex items-center gap-4">
        <button className="text-[9px] uppercase tracking-[0.14em] text-[#333] hover:text-[#666] transition-colors">
          HELP
        </button>
        <button className="text-[9px] uppercase tracking-[0.14em] text-[#333] hover:text-[#666] transition-colors">
          THEME
        </button>
      </div>
    </header>
  )
}
