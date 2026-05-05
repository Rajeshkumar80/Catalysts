"use client"

import { useState } from "react"
import { Onboarding } from "@/components/codejournal/onboarding"
import { MainApp } from "@/components/codejournal/main-app"

export default function CodeJournalPage() {
  const [isOnboarded, setIsOnboarded] = useState(false)
  const [onboardingData, setOnboardingData] = useState<{
    language: string
    existingKnowledge: string
    recentConfusion: string
  } | null>(null)

  const handleOnboardingComplete = (data: {
    language: string
    existingKnowledge: string
    recentConfusion: string
  }) => {
    setOnboardingData(data)
    setIsOnboarded(true)
  }

  if (!isOnboarded) {
    return <Onboarding onComplete={handleOnboardingComplete} />
  }

  return <MainApp initialData={onboardingData!} />
}
