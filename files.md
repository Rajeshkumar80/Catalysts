✦ Based on a deep analysis of the Nodepad repository (and its local "Code Journal" prototype), here is a comprehensive
  breakdown of how it works, from the code to the user experience.

  ---

  1. What is Nodepad? (The Big Picture)
  Nodepad is a spatial research tool. Unlike standard AI chats (like ChatGPT) where your conversation is a long, linear
  scroll, Nodepad treats your thoughts as objects on an infinite canvas. It uses AI not just to "chat," but to organize,
  classify, and connect your ideas automatically.

  ---

  2. Frontend Architecture: The Visual Mind
  The frontend is built with cutting-edge web technologies to ensure a fluid, "spatial" feel.
   * Framework: Next.js (App Router) & React 19. It uses the latest React features for high performance.
   * The Canvas: Powered by React Flow (@xyflow/react). This allows you to drag notes, zoom in/out, and draw connections
     between ideas.
   * Animations: Framer Motion is used for "fluid transitions." When you switch views, the notes don't just jump; they
     glide into their new positions.
   * Styling: Tailwind CSS v4. It uses a "dark-mode-first" aesthetic with a minimalist, professional look.

  ---

  3. The "Working" (The AI Pipeline)
  This is where the "minute details" of the logic reside. When you type a note in the Entry Bar, a sequence of events
  triggers:

   1. AI Classification: The app sends your text to an AI (OpenRouter, OpenAI, or Claude). It uses a specialized prompt
      to classify your note into one of 14 types:
       * Claim, Question, Idea, Task, Entity, Quote, Reference, Definition, Opinion, Reflection, Narrative, Comparison,
         Thesis, or General.
   2. Annotation: The AI doesn't just label the note; it adds a tiny annotation—a bit of "AI context" to help you see
      the note from a different angle.
   3. Inferred Connections: The AI scans your other notes on the canvas. If it finds a relationship (like "Note A
      provides evidence for Note B"), it draws a visual edge between them automatically.
   4. Emergent Synthesis: Once you have a cluster of notes, the AI "summarizes" the collective insight into a single
      Thesis statement, which appears in the UI as the "heart" of your research.

  ---

  4. Spatial Layout Algorithms (The Math)
  Nodepad offers three ways to view your data, each using a different mathematical logic:
   * Tiling (BSP): Uses Binary Space Partitioning. It recursively splits the screen in half (horizontally or vertically)
     to give each note its own non-overlapping "tile," similar to how a tiling window manager works.
   * Kanban: A classic organization view where notes are sorted into vertical columns based on their Type (e.g., all
     "Questions" in one column).
   * Graph View: Uses a D3.js Force-Directed Simulation. Notes act like magnets—they repel each other to avoid clutter
     but are pulled together by their connections. The "centrality-radial" logic ensures the most important (most
     connected) notes move toward the center.

  ---

  5. Backend & Security
  Nodepad is "Local-First," meaning it values your privacy above all else.
   * No Database: There is no central server saving your notes. Everything is stored in your browser's localStorage
     (nodepad-projects). If you clear your browser data, you clear your notes.
   * API Proxy (proxy.ts): This is a small but critical piece of backend code. It acts as a "middleman" for Web
     Grounding. When the AI needs to search the web to verify a claim, the proxy fetches the website content.
       * Minute Detail: It includes SSRF (Server-Side Request Forgery) protection to ensure it can't be used to attack
         private networks, and Origin Checks so only the official Nodepad app can use it.

  ---

  6. Summary for the Local Version
  In your local workspace, you have a specialized version called Code Journal.
   * It focuses on Learning Cycles.
   * Instead of "Claims" and "Quotes," it uses types like CONCEPT, CONFLICT (when you're confused), ASSIGNMENT
     (AI-generated tasks), and RESOLVED (when you've mastered a concept).
   * It visualizes your learning progress as a "Knowledge Canvas" where you can see how today's pointers build on
     yesterday's arrays.

  In simple terms: Nodepad is like a "digital whiteboard with a brain." You throw your messy thoughts at it, and the AI
  works in the background to clean them up, categorize them, and show you how they all fit together.

  [Active Topic: Synthesizing Project Analysis]
