# Running the Discovery Skill on Hermes Agent (self-hosted, local model)

This is the **framework path**: use Nous Research's *Hermes Agent* instead of the
hand-rolled `harness.py`. The framework already gives you the agent loop, tools
(terminal, file I/O, web search), persistent memory, and — most importantly — a
**skills system that uses the exact `SKILL.md` format we already wrote**. So our
`product-discovery-agent` skill drops straight in.

> Two different pieces, two different actions:
> 1. **Hermes Agent** = the framework → you *install* it.
> 2. **A model** = the brain → your *local Ollama* serves it; the framework talks to it.
> You are NOT `ollama pull`-ing Hermes Agent. You install the framework, then point it
> at a model you run.

Source of truth: the official docs at https://hermes-agent.nousresearch.com/docs
(MIT-licensed, repo at https://github.com/NousResearch/hermes-agent). Commands below
are from those docs — re-check them, since the project moves fast.

---

## Step 1 — Install the framework

macOS / Linux / WSL2:

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
source ~/.zshrc      # or ~/.bashrc
```

(There's also a desktop installer for macOS/Windows on the site if you prefer a GUI.)

Settings land in `~/.hermes/` — secrets in `~/.hermes/.env`, config in
`~/.hermes/config.yaml`, skills in `~/.hermes/skills/`.

## Step 2 — Point it at your local Ollama (the no-cost brain)

You already have Ollama running, so use the **Custom Endpoint** provider. Run the
interactive picker:

```bash
hermes model      # choose: Custom Endpoint (vLLM / SGLang / Ollama / OpenAI-compatible)
```

When prompted, give it:
- **Base URL:** `http://localhost:11434/v1`
- **API key:** any non-empty string (Ollama ignores it)
- **Model name:** the tag you pulled, e.g. `hermes3`

> **Critical constraint — 64K context minimum.** Hermes Agent *rejects* models with
> less than 64,000 tokens of context at startup, because its tool-calling loop needs
> the working memory. Ollama models often default to ~4K–8K, so you must raise it.
> Easiest: create a context-bumped variant.

```bash
# Make a 64K-context version of your model so Hermes Agent accepts it
cat > Modelfile <<'EOF'
FROM hermes3
PARAMETER num_ctx 65536
EOF
ollama create hermes3-64k -f Modelfile
# then in `hermes model`, use the model name: hermes3-64k
```

Reality check: an 8B model holding 64K context is memory-hungry. If it's sluggish or
your machine struggles, either step up to a box with more VRAM/RAM and run
`hermes3:70b`, or pick a different local model with strong long-context + tool-calling.

## Step 3 — Verify a plain chat works first

Don't add anything until this is clean (the docs are emphatic about this):

```bash
hermes --tui
# then type:  Summarize what you can do in 3 bullets.
```

If it answers over multiple turns and can use a tool, you're past the hard part.
If replies are empty/garbled, re-run `hermes model` (usually wrong endpoint, model
name, or context) and `hermes doctor`.

## Step 4 — Install our discovery skill

Our skill is already in the correct layout (`SKILL.md` + `references/`). Just copy the
folder into the skills directory:

```bash
# from this repo
cp -r ../product-discovery-agent ~/.hermes/skills/product-discovery-agent
# (the skill folder is the one containing SKILL.md and references/)
```

Hermes scans `~/.hermes/skills/` and turns each into a slash command automatically.
Confirm:

```bash
hermes skills            # should list product-discovery-agent
```

## Step 5 — Run it

```bash
hermes --tui
```

Then either let it pick the skill on its own, or invoke it explicitly:

```text
/product-discovery-agent Run discovery for a self-hosted WhatsApp ops hub.
Primary competitors: Wati, Respond.io, Interakt. Depth: Medium.
```

It will research, build `discovery.md`, and (per the skill) **pause at each decision
gate** to ask for your approval — you respond right in the chat. When the final gate
passes and you approve, it produces `build.md`.

---

## What changes vs. the DIY harness

- **`harness.py` / `tools.py` are no longer needed on this path** — Hermes Agent *is*
  the harness. Keep them as a reference/fallback, but you won't run them here.
- **Gate enforcement moves from code to conversation.** In the DIY harness,
  `request_gate_approval()` blocked on `input()` so the model *couldn't* skip a gate.
  The framework runs the loop itself, so gates now rely on (a) the skill instructing it
  to stop and (b) you holding the line in the interactive session. If you want hard
  enforcement, run it interactively (not via an unattended gateway/cron) so you're
  there to approve each gate. With a smaller local model, watch it — it's likelier to
  drift past a gate than a frontier model.
- **You gain** persistent memory, a real tool suite, MCP server support, and the option
  to later expose this over Telegram/Slack/etc. via `hermes gateway` — overkill for
  discovery, but there if you want it.

## Optional: share the skill as a "tap"

If you want the skill installable on other machines/teammates by name, push a repo laid
out as `skills/product-discovery-agent/SKILL.md` and:

```bash
hermes skills tap add <you>/<repo>
hermes skills install <you>/<repo>/product-discovery-agent
```

## The standing recommendation

Validate the `SKILL.md` logic on a strong model first (free, best reasoning), then run
that proven text here on your local model. You'll never be debugging prompt quality and
infrastructure at the same time.
