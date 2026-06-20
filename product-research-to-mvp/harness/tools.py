"""Tools the harness runs on Hermes's behalf.

Hermes only emits JSON saying "call web_search with these args". This module is
what actually *does* the work and hands the result back. Keep each tool small and
boring — return a string (or short text), because that string goes straight back
into the model's context.
"""

from __future__ import annotations

import json
import os
import re
import urllib.request
from pathlib import Path

# All discovery output lives in ./workspace next to this file. The framework says
# "two documents only", so we keep it deliberately small.
WORKSPACE = Path(__file__).parent / "workspace"
WORKSPACE.mkdir(exist_ok=True)


# --------------------------------------------------------------------------- #
# Tool implementations
# --------------------------------------------------------------------------- #
def web_search(query: str, max_results: int = 5) -> str:
    """Search the web. Uses Tavily if TAVILY_API_KEY is set, else returns a hint.

    Tavily has a free tier and a dead-simple HTTP API, which is why it's the
    default. Swap in SearXNG (fully self-hosted) by replacing this function body.
    """
    key = os.environ.get("TAVILY_API_KEY")
    if not key:
        return (
            "web_search is not configured. Set TAVILY_API_KEY (free tier at "
            "tavily.com) or replace this function with a SearXNG call. "
            "Proceeding without live results."
        )
    payload = json.dumps(
        {"api_key": key, "query": query, "max_results": max_results}
    ).encode()
    req = urllib.request.Request(
        "https://api.tavily.com/search",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
    except Exception as exc:  # fail loud but don't crash the loop
        return f"web_search error: {exc}"
    lines = []
    for r in data.get("results", []):
        lines.append(f"- {r.get('title')} ({r.get('url')})\n  {r.get('content', '')[:300]}")
    return "\n".join(lines) or "No results."


def fetch_url(url: str) -> str:
    """Fetch a page and return readable-ish text (tags stripped).

    This is the cheap version. For JS-heavy product pages (most modern SaaS),
    upgrade to Playwright — see README. Returns first ~6000 chars to stay light.
    """
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
    except Exception as exc:
        return f"fetch_url error: {exc}"
    text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:6000]


def read_doc(filename: str) -> str:
    """Read discovery.md or build.md back so the model can extend it."""
    path = WORKSPACE / Path(filename).name  # name-only: no path escapes
    if not path.exists():
        return f"(empty — {filename} does not exist yet)"
    return path.read_text(encoding="utf-8")


def write_doc(filename: str, content: str) -> str:
    """Create or overwrite a discovery document. Only .md files in the workspace."""
    name = Path(filename).name
    if not name.endswith(".md"):
        return "Refused: only .md files are allowed (two-documents rule)."
    path = WORKSPACE / name
    path.write_text(content, encoding="utf-8")
    return f"Wrote {len(content)} chars to {path}"


def request_gate_approval(gate: str, confidence: int, summary: str) -> str:
    """Pause the whole loop and ask the human to approve a decision gate.

    This is the safety catch the diagram talks about: gate discipline lives in
    CODE, not in the prompt, because a local open model won't reliably stop
    itself. The loop literally blocks on input() here.
    """
    print("\n" + "=" * 70)
    print(f"  DECISION GATE: {gate}")
    print(f"  Model confidence: {confidence}%")
    print(f"  Summary: {summary}")
    print("=" * 70)
    answer = input("  Approve and continue? [y]es / [n]o + feedback: ").strip()
    if answer.lower().startswith("y"):
        return "APPROVED by operator. Continue to the next phase."
    return f"NOT approved. Operator feedback: {answer or '(none)'} — revise before continuing."


# --------------------------------------------------------------------------- #
# Registry + OpenAI-format schemas (this is what Hermes sees)
# --------------------------------------------------------------------------- #
REGISTRY = {
    "web_search": web_search,
    "fetch_url": fetch_url,
    "read_doc": read_doc,
    "write_doc": write_doc,
    "request_gate_approval": request_gate_approval,
}

SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web for competitor info, reviews, pricing, sentiment.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "max_results": {"type": "integer", "default": 5},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "fetch_url",
            "description": "Fetch and read a specific web page (product page, docs, pricing).",
            "parameters": {
                "type": "object",
                "properties": {"url": {"type": "string"}},
                "required": ["url"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_doc",
            "description": "Read back discovery.md or build.md to extend it.",
            "parameters": {
                "type": "object",
                "properties": {"filename": {"type": "string"}},
                "required": ["filename"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_doc",
            "description": "Create/overwrite discovery.md or build.md. Markdown only.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {"type": "string"},
                    "content": {"type": "string"},
                },
                "required": ["filename", "content"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "request_gate_approval",
            "description": "Call this at EVERY decision gate. Pauses for human approval.",
            "parameters": {
                "type": "object",
                "properties": {
                    "gate": {"type": "string", "description": "e.g. 'Gate 1'"},
                    "confidence": {"type": "integer", "description": "0-100"},
                    "summary": {"type": "string"},
                },
                "required": ["gate", "confidence", "summary"],
            },
        },
    },
]


def run_tool(name: str, arguments: str) -> str:
    """Dispatch a tool call. `arguments` is the JSON string the model produced."""
    fn = REGISTRY.get(name)
    if fn is None:
        return f"Unknown tool: {name}"
    try:
        kwargs = json.loads(arguments or "{}")
    except json.JSONDecodeError:
        return f"Bad JSON arguments for {name}: {arguments!r}"
    try:
        return str(fn(**kwargs))
    except TypeError as exc:
        return f"Bad arguments for {name}: {exc}"
