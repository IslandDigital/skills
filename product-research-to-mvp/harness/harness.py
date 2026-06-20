"""Minimal agent harness that runs the product-discovery SKILL.md on a local
Nous Hermes model served by Ollama (or any OpenAI-compatible endpoint).

This is the "harness" box from the architecture diagram. It does four jobs:
  1. loads SKILL.md as the system prompt (the model's instructions),
  2. sends your request,
  3. watches replies for tool calls and runs them (via tools.py),
  4. loops until the model answers with no more tool calls.

The gates are enforced in tools.request_gate_approval(), which blocks on input()
so a local model can't barrel past them.

Run:  python harness.py "Run discovery for a self-hosted WhatsApp ops hub vs Wati, Respond.io, Interakt"
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from openai import OpenAI  # pip install openai

import tools

# --- Config: point the OpenAI SDK at your LOCAL Ollama, not OpenAI's servers --- #
# Ollama exposes an OpenAI-compatible API at /v1. The api_key is ignored by Ollama
# but the SDK requires a non-empty string. To use vLLM instead, just change BASE_URL.
BASE_URL = os.environ.get("LLM_BASE_URL", "http://localhost:11434/v1")
API_KEY = os.environ.get("LLM_API_KEY", "ollama")
MODEL = os.environ.get("LLM_MODEL", "hermes3")  # e.g. hermes3, hermes3:70b
MAX_STEPS = int(os.environ.get("MAX_STEPS", "40"))  # safety cap on loop length

SKILL_PATH = Path(__file__).parent / "SKILL.md"

client = OpenAI(base_url=BASE_URL, api_key=API_KEY)


def load_system_prompt() -> str:
    """The skill file IS the system prompt. On a frontier host this gets auto-
    injected; on Hermes we paste it in ourselves."""
    skill = SKILL_PATH.read_text(encoding="utf-8")
    return (
        "You are an autonomous product-discovery agent. Follow the instructions "
        "below exactly. You have tools; use them to do real research rather than "
        "guessing. Call request_gate_approval at EVERY decision gate and wait for "
        "the result before continuing.\n\n"
        "=== SKILL.md ===\n" + skill
    )


def run(task: str) -> None:
    messages = [
        {"role": "system", "content": load_system_prompt()},
        {"role": "user", "content": task},
    ]

    for step in range(MAX_STEPS):
        resp = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools.SCHEMAS,
            tool_choice="auto",
            temperature=0.3,
        )
        msg = resp.choices[0].message

        # Persist the assistant turn (including any tool_calls) into history.
        messages.append(msg.model_dump(exclude_none=True))

        if not msg.tool_calls:
            # No tools requested → the model is talking to you. Print and stop.
            print("\n--- Hermes ---\n" + (msg.content or "(no content)"))
            return

        # The model asked for one or more tools. Run each, append the results.
        for call in msg.tool_calls:
            name = call.function.name
            args = call.function.arguments
            print(f"\n[tool] {name}({args[:120]}{'…' if len(args) > 120 else ''})")
            result = tools.run_tool(name, args)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "name": name,
                    "content": result,
                }
            )

    print(f"\n[stopped] hit MAX_STEPS={MAX_STEPS}. Check workspace/ for partial docs.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python harness.py "your discovery request"')
        sys.exit(1)
    run(" ".join(sys.argv[1:]))
