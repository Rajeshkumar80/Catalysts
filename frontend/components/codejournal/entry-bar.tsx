"use client"

import { useState, useRef, useEffect } from "react"

interface EntryBarProps {
  onSubmit: (content: string) => void
}

export function EntryBar({ onSubmit }: EntryBarProps) {
  const [content, setContent] = useState("I've been working through pointer arithmetic today and realized that arr[i] is just syntactic sugar for *(arr + i)...")
  const inputRef = useRef<HTMLInputElement>(null)

  useEffect(() => {
    inputRef.current?.focus()
  }, [])

  const handleSubmit = () => {
    if (content.trim()) {
      onSubmit(content)
      setContent("")
    }
  }

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault()
      handleSubmit()
    }
  }

  return (
    <div className="h-14 border-t border-[#111] flex items-center px-4 gap-4">
      <span className="text-[9px] uppercase tracking-[0.14em] text-[#333]">
        ENTRY
      </span>
      
      <div className="flex-1 relative">
        <input
          ref={inputRef}
          type="text"
          value={content}
          onChange={(e) => setContent(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Write your thoughts..."
          className="w-full bg-transparent text-[12px] text-[#ccc] placeholder:text-[#333] focus:outline-none font-light"
        />
        <span className="absolute right-0 top-1/2 -translate-y-1/2 w-[2px] h-4 bg-[#00e676] cursor-blink" />
      </div>
      
      <div className="flex items-center gap-4 text-[9px] text-[#222]">
        <span>⌘Z undo</span>
        <span>⌘K commands</span>
        <span className="text-[#444]">↵ submit</span>
      </div>
    </div>
  )
}
