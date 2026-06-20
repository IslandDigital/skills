# Product Discovery Agent — self-hosted Hermes starter

A minimal, runnable agent that executes the product-discovery framework
(`SKILL.md`) on a **local Nous Hermes** model. No API bills, no data leaving your
machine. This is the starter from the architecture diagram — get it running, then
harden it.

```
discovery-agent-hermes/
├── SKILL.md          # the discovery framework — used as the system prompt
├── harness.py        # the agent loop (talks to Hermes, runs tools, enforces gates)
├── tools.py          # the tools Hermes can call: search, fetch, read/write docs, gate
├── requirements.txt
└── workspace/        # discovery.md and build.md land here (created on first run)
```

## How it fits together

Hermes is only a brain: it reads text and writes text. It cannot search, scrape,
or save files. `harness.py` is the program that sits in the middle — it feeds
Hermes `SKILL.md` as instructions, then runs whatever tool Hermes asks for and
shows it the result, looping until the docs are done. Gate approvals block on your
keyboard so a local model can't skip them.

## Setup (about 15 minutes)

### 1. Install Ollama and pull Hermes
Ollama is the easiest way to serve an open model locally. It exposes an
OpenAI-compatible API at `http://localhost:11434/v1`, which is why the harness can
use the standard `openai` Python package.

```bash
# macOS / Linux — see https://ollama.com/download for the installer
curl -fsSL https://ollama.com/install.sh | sh

# Pull a Hermes model. Start small to confirm it runs, then size up.
ollama pull hermes3          # ~8B, runs on a laptop
# ollama pull hermes3:70b    # much stronger reasoning, needs a big GPU / lots of RAM
```

Confirm it works: `ollama run hermes3 "say hello"`.

> **Tool calling matters.** This harness relies on the model emitting tool calls.
> Hermes models are trained for function calling, so use a Hermes tag. If you swap
> in a model that doesn't support tools, the loop won't be able to act.

### 2. Install Python deps

```bash
cd discovery-agent-hermes
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### 3. (Recommended) add a search key
Without this the agent still runs but can't pull live results.

```bash
export TAVILY_API_KEY="tvly-..."   # free tier at https://tavily.com
```

### 4. Run it

```bash
python harness.py "Run discovery for a self-hosted WhatsApp ops hub. Primary competitors: Wati, Respond.io, Interakt. Depth: Medium."
```

You'll see `[tool] web_search(...)` lines as it works, and the loop will **pause at
each decision gate** asking you to approve. When it finishes, open
`workspace/discovery.md`.

## Configuration (env vars)

| Var             | Default                       | Purpose                              |
|-----------------|-------------------------------|--------------------------------------|
| `LLM_MODEL`     | `hermes3`                     | which Ollama model to use            |
| `LLM_BASE_URL`  | `http://localhost:11434/v1`   | point at vLLM or a remote box instead|
| `LLM_API_KEY`   | `ollama`                      | ignored by Ollama; required by SDK   |
| `TAVILY_API_KEY`| —                             | enables live web search              |
| `MAX_STEPS`     | `40`                          | safety cap on loop iterations        |

## Upgrades (when the starter isn't enough)

- **Better page reading:** modern SaaS pages are JS-rendered, so `fetch_url`'s
  tag-stripping will miss content. Install Playwright (`pip install playwright &&
  playwright install chromium`) and replace `fetch_url` in `tools.py` with a
  Playwright render-then-extract.
- **vLLM instead of Ollama:** faster and built for serving. Run your Hermes weights
  under vLLM's OpenAI server and set `LLM_BASE_URL` to it. No harness changes.
- **Fully self-hosted search:** swap Tavily for a SearXNG instance and rewrite
  `web_search` to query it — keeps everything on your infrastructure.
- **Stronger gate discipline / structure:** if the 8B model wanders, move to
  `hermes3:70b`, lower `temperature`, or have the harness reject a phase that
  skipped its `request_gate_approval` call.

## The honest caveat

A small local model is weaker at the judgment-heavy parts — ruthless MVP reduction
and gate discipline — than a frontier model. Validate the `SKILL.md` prompt logic
on a strong hosted model first (where it's free and best), then run that proven
text here. The gates being enforced in `tools.py` (not just the prompt) is your
safety net.
