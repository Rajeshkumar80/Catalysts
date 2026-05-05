import os
import json
import requests
import google.generativeai as genai
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=GOOGLE_API_KEY)


def extract_concept_tags(raw_text: str) -> List[Dict[str, str]]:
    """
    Call NVIDIA NIM to extract concept tags from a journal entry.
    Returns a list of {label, tier} dicts.
    Returns empty list on any failure — never crashes the caller.
    """
    if not NVIDIA_API_KEY or NVIDIA_API_KEY == "your_nvidia_api_key_here":
        print("WARNING: NVIDIA_API_KEY not set, skipping concept tagging")
        return []

    url = "https://integrate.api.nvidia.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {NVIDIA_API_KEY}",
        "Content-Type": "application/json",
    }

    prompt = (
        "Read this journal entry written by a programming student and extract all concepts mentioned. "
        "Return ONLY a valid JSON array with no other text. "
        "Each item has label and tier fields. "
        "Tier must be exactly one of: Domain, Concept, Implementation.\n\n"
        f"Entry: {raw_text}\n\n"
        "Example output:\n"
        '[{ "label": "Systems Programming", "tier": "Domain" },\n'
        '{ "label": "Memory Management", "tier": "Concept" },\n'
        '{ "label": "malloc", "tier": "Implementation" }]'
    )

    payload = {
        "model": "meta/llama-3.1-70b-instruct",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
        "max_tokens": 1024,
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()

        content = data.get("choices", [{}])[0].get("message", {}).get("content", "").strip()

        # Strip markdown code fences if present
        if content.startswith("```"):
            lines = content.split("\n")
            content = "\n".join(lines[1:])
            if content.endswith("```"):
                content = content[:-3]
            content = content.strip()

        tags = json.loads(content)

        if isinstance(tags, list):
            return tags

        print(f"WARNING: NIM returned non-list JSON: {tags}")
        return []

    except Exception as e:
        print(f"WARNING: NIM concept tagging failed: {e}")
        return []


def _strip_code_fences(text: str) -> str:
    """Remove markdown code fences from a string."""
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        # Drop first line (```json or ```) and last line (```)
        inner = lines[1:] if len(lines) > 1 else lines
        if inner and inner[-1].strip() == "```":
            inner = inner[:-1]
        text = "\n".join(inner).strip()
    return text


def call_gemini_god_prompt(
    language: str,
    knowledge_summary: str,
    journal_entry: str,
    concept_tags: List[Dict[str, str]],
) -> Dict[str, Any]:
    """
    Call Gemini with the God Prompt.
    Returns parsed dict with new_nodes, new_edges, conflicts, synthesis,
    assignment, updated_summary.
    Raises ValueError on failure.
    """
    if not GOOGLE_API_KEY or GOOGLE_API_KEY == "your_google_api_key_here":
        raise ValueError("GOOGLE_API_KEY is not configured in .env")

    concept_tags_str = json.dumps(concept_tags, indent=2)

    prompt = f"""You are a programming mentor for a student learning {language}.

Here is their current knowledge summary:
{knowledge_summary}

Here is today's new journal entry:
{journal_entry}

Here are the concept tags extracted from today's entry:
{concept_tags_str}

Return ONLY a valid JSON object with exactly these fields and absolutely no other text, no markdown, no backticks:
{{
  "new_nodes": [
    {{
      "id": "unique_string_id",
      "label": "concept name",
      "tier": "Domain|Concept|Implementation",
      "confidence": 0.0
    }}
  ],
  "new_edges": [
    {{
      "source": "node_label",
      "target": "node_label",
      "type": "PREREQUISITE|SIMILARITY|PART_OF",
      "rationale": "one sentence justifying this connection"
    }}
  ],
  "conflicts": [
    {{
      "node_label": "label of conflicting node",
      "reason": "what this entry contradicts"
    }}
  ],
  "synthesis": "one sentence connecting today to the past",
  "assignment": "one specific 15-minute edge case challenge",
  "updated_summary": "updated knowledge state in 5 sentences max"
}}"""

    raw_text = ""
    try:
        model = genai.GenerativeModel("gemini-pro")
        response = model.generate_content(prompt)
        raw_text = response.text

        cleaned = _strip_code_fences(raw_text)
        result = json.loads(cleaned)

        required_keys = ["new_nodes", "new_edges", "conflicts", "synthesis", "assignment", "updated_summary"]
        for key in required_keys:
            if key not in result:
                raise ValueError(f"Gemini response missing required key: '{key}'")

        return result

    except json.JSONDecodeError as e:
        print(f"ERROR: Gemini God Prompt returned invalid JSON:\n{raw_text}")
        raise ValueError(f"Gemini JSON parse error: {e}")
    except Exception as e:
        print(f"ERROR: Gemini God Prompt call failed: {e}")
        raise


def call_gemini_onboard(
    language: str,
    existing_knowledge: str,
    recent_confusion: str,
) -> Dict[str, Any]:
    """
    Call Gemini to generate starter nodes and a first assignment during onboarding.
    Returns dict with 'nodes' list and 'assignment' string.
    Raises ValueError on failure.
    """
    if not GOOGLE_API_KEY or GOOGLE_API_KEY == "your_google_api_key_here":
        raise ValueError("GOOGLE_API_KEY is not configured in .env")

    prompt = f"""You are onboarding a new student learning {language}.

Their existing knowledge:
{existing_knowledge}

Their recent confusion:
{recent_confusion}

Generate starter nodes to map their current understanding and a first assignment to address their confusion.

Return ONLY a valid JSON object with exactly these fields and absolutely no other text, no markdown, no backticks:
{{
  "nodes": [
    {{
      "label": "concept name",
      "tier": "Domain|Concept|Implementation",
      "confidence": 0.5
    }}
  ],
  "assignment": "one specific 15-minute challenge to address their confusion"
}}"""

    raw_text = ""
    try:
        model = genai.GenerativeModel("gemini-pro")
        response = model.generate_content(prompt)
        raw_text = response.text

        cleaned = _strip_code_fences(raw_text)
        result = json.loads(cleaned)

        if "nodes" not in result or "assignment" not in result:
            raise ValueError("Gemini onboard response missing 'nodes' or 'assignment'")

        return result

    except json.JSONDecodeError as e:
        print(f"ERROR: Gemini onboard returned invalid JSON:\n{raw_text}")
        raise ValueError(f"Gemini JSON parse error: {e}")
    except Exception as e:
        print(f"ERROR: Gemini onboard call failed: {e}")
        raise
