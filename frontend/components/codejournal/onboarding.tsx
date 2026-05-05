"use client"

import { useState, useEffect } from "react"
import { ChevronDown } from "lucide-react"

interface OnboardingProps {
  onComplete: (data: {
    language: string
    existingKnowledge: string
    recentConfusion: string
  }) => void
}

const LANGUAGES = ["C", "Python", "JavaScript", "Java", "Rust", "Go"]

export function Onboarding({ onComplete }: OnboardingProps) {
  const [step, setStep] = useState(0)
  const [language, setLanguage] = useState("")
  const [existingKnowledge, setExistingKnowledge] = useState("")
  const [recentConfusion, setRecentConfusion] = useState("")
  const [isDropdownOpen, setIsDropdownOpen] = useState(false)
  const [fadeIn, setFadeIn] = useState(true)

  useEffect(() => {
    setFadeIn(true)
  }, [step])

  const handleNext = () => {
    setFadeIn(false)
    setTimeout(() => {
      if (step === 0 && language) {
        setStep(1)
      } else if (step === 1 && existingKnowledge) {
        setStep(2)
      } else if (step === 2 && recentConfusion) {
        onComplete({ language, existingKnowledge, recentConfusion })
      }
    }, 300)
  }

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === "Enter") {
      handleNext()
    }
  }

  return (
    <div className="min-h-screen bg-black flex items-center justify-center">
      <div 
        className={`max-w-md w-full px-8 transition-opacity duration-300 ${
          fadeIn ? "opacity-100" : "opacity-0"
        }`}
      >
        {step === 0 && (
          <div className="space-y-6">
            <label className="block text-[9px] uppercase tracking-[0.14em] text-[#333]">
              WHAT LANGUAGE ARE YOU LEARNING?
            </label>
            <div className="relative">
              <button
                onClick={() => setIsDropdownOpen(!isDropdownOpen)}
                className="w-full bg-black border border-[#111] rounded-md px-4 py-3 text-left text-[12px] text-[#888] hover:border-[#222] transition-colors flex items-center justify-between"
              >
                <span className={language ? "text-[#ccc]" : "text-[#333]"}>
                  {language || "Select a language"}
                </span>
                <ChevronDown className="w-4 h-4 text-[#333]" />
              </button>
              {isDropdownOpen && (
                <div className="absolute top-full left-0 right-0 mt-1 bg-black border border-[#111] rounded-md overflow-hidden z-10">
                  {LANGUAGES.map((lang) => (
                    <button
                      key={lang}
                      onClick={() => {
                        setLanguage(lang)
                        setIsDropdownOpen(false)
                      }}
                      className="w-full px-4 py-2 text-left text-[12px] text-[#888] hover:bg-[#111] hover:text-[#ccc] transition-colors"
                    >
                      {lang}
                    </button>
                  ))}
                </div>
              )}
            </div>
            {language && (
              <button
                onClick={handleNext}
                className="text-[9px] uppercase tracking-[0.14em] text-[#00e676] hover:text-[#00ff88] transition-colors"
              >
                CONTINUE →
              </button>
            )}
          </div>
        )}

        {step === 1 && (
          <div className="space-y-6">
            <label className="block text-[9px] uppercase tracking-[0.14em] text-[#333]">
              WHAT DO YOU ALREADY KNOW ABOUT {language.toUpperCase()}?
            </label>
            <textarea
              value={existingKnowledge}
              onChange={(e) => setExistingKnowledge(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="I know about variables, basic loops, functions..."
              className="w-full bg-black border border-[#111] rounded-md px-4 py-3 text-[12px] text-[#ccc] placeholder:text-[#333] focus:outline-none focus:border-[#222] resize-none h-24"
              autoFocus
            />
            {existingKnowledge && (
              <button
                onClick={handleNext}
                className="text-[9px] uppercase tracking-[0.14em] text-[#00e676] hover:text-[#00ff88] transition-colors"
              >
                CONTINUE →
              </button>
            )}
          </div>
        )}

        {step === 2 && (
          <div className="space-y-6">
            <label className="block text-[9px] uppercase tracking-[0.14em] text-[#333]">
              WHAT CONFUSED YOU RECENTLY?
            </label>
            <textarea
              value={recentConfusion}
              onChange={(e) => setRecentConfusion(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="I got confused about pointers and memory..."
              className="w-full bg-black border border-[#111] rounded-md px-4 py-3 text-[12px] text-[#ccc] placeholder:text-[#333] focus:outline-none focus:border-[#222] resize-none h-24"
              autoFocus
            />
            {recentConfusion && (
              <button
                onClick={handleNext}
                className="text-[9px] uppercase tracking-[0.14em] text-[#00e676] hover:text-[#00ff88] transition-colors"
              >
                START JOURNALING →
              </button>
            )}
          </div>
        )}

        <div className="flex gap-2 mt-12 justify-center">
          {[0, 1, 2].map((i) => (
            <div
              key={i}
              className={`w-1.5 h-1.5 rounded-full transition-colors ${
                i === step ? "bg-[#00e676]" : "bg-[#111]"
              }`}
            />
          ))}
        </div>
      </div>
    </div>
  )
}
