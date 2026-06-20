---
name: product-research-to-mvp
description: Run a structured, multi-phase product discovery for a software product before any code is written. Use whenever the user wants to discover, validate, or define a product against its competitors — phrases like "do product discovery", "research the competitors for X", "find the smallest MVP that matches the leaders", "build me a discovery doc", "what should we actually build", or when they reference competitor research, feature/persona/complaint matrices, or want a discovery.md / build.md pair. Trigger this even if the user only describes the goal (e.g. "I want to figure out the minimum WhatsApp ops tool that beats Wati") without naming the framework. Do NOT trigger for pure implementation, coding, or architecture work — this skill deliberately stops before the build.
version: 1.0.0
author: David Salami
license: MIT
metadata:
  hermes:
    tags: [discovery, product, research, mvp, competitive-analysis]
---

# Product Discovery Agent

A disciplined competitive-discovery workflow that produces exactly two artifacts —
`discovery.md` (the research source of truth) and `build.md` (everything needed to build) —
and **nothing else** unless the user explicitly asks. The whole point is to discover the
*smallest* product that delivers ~80% of the value of the market leaders, with every claim
grounded in research rather than guesswork.

The original framework named proprietary engines ("Kimi", "Codex", "Last30Days",
"Printing Press"). Those are just roles. This skill maps each role onto tools that are
actually available, so you can run the whole thing here.

## Operating principles (read first)

- **Stop at every decision gate.** Gates are not decoration. At each one, state your
  confidence (a 0–100% score), list open questions, assumptions, and risks, then *ask the
  user to approve* before continuing. The user may say "auto-run" to skip pauses — honor that,
  but still record gate verdicts in the doc.
- **Do not start building.** No code, no architecture, no API design, no schema — until
  `discovery.md` is explicitly approved. If the user pushes to build early, point them back
  to the open gate. This restraint is the source of the skill's value.
- **Two documents only.** Everything lands in `discovery.md` then `build.md`. Don't spawn a
  pile of side files. If you need scratch space, keep it in your head or a temp note.
- **Research-grounded, not vibes.** Every persona, feature, and complaint should trace to a
  source (a competitor page, a review, a forum thread). Cite as you go.
- **Update continuously.** `discovery.md` is living — append findings as each phase completes
  rather than writing it all at the end.

## Tool mapping (which capability plays which role)

| Framework role        | Use this here                                                            |
|-----------------------|--------------------------------------------------------------------------|
| Kimi (deep research)  | The `deep-research` skill, or `WebSearch` + `web_fetch` fan-out          |
| Last30Days (sentiment)| The `last30days` skill (Reddit/X/YouTube/HN/web in the last 30 days)     |
| Printing Press (product/tech teardown) | Claude-in-Chrome MCP to walk live product pages, docs, pricing, API refs |
| Codex (synthesis)     | You — reason over collected data to build the unified models             |
| Parallelism           | Subagents (Task tool) — one competitor per agent keeps context clean     |

If a tool isn't connected, degrade gracefully: fall back to `WebSearch` + `web_fetch`, and
flag in the doc that sentiment/teardown depth was limited.

## Step 0 — Collect configuration

Before any research, gather these. Ask for whatever the user hasn't already given:

```
TARGET_PRODUCT        = what we're trying to build (one line)
PRIMARY_COMPETITORS   = the 2–4 head-to-head rivals
SECONDARY_COMPETITORS = adjacent / partial overlap
REFERENCE_PRODUCTS    = "feels like" products to borrow UX from
SUCCESS_CRITERIA      = how we'll know the product won
RESEARCH_DEPTH        = Light | Medium | Deep
```

`RESEARCH_DEPTH` sets effort: **Light** = web search only, 1 pass per competitor;
**Medium** = add last30days sentiment + a Chrome walkthrough of each primary;
**Deep** = subagent per competitor, full teardown, all comparison pairs, technical landscape.

Use `AskUserQuestion` to collect these efficiently if several are missing.

## Phase 0 — Category boundary definition

Write the opening of `discovery.md`. Define: **Core problem · Primary user · Primary
workflow · Out-of-scope capabilities**.

> **Decision Gate 0 — Can the product be explained in one paragraph?**
> If not, stop and refine with the user. A fuzzy boundary poisons every later phase.

## Building `discovery.md`

Create `discovery.md` and grow it section by section. Section order and the matrices each
phase must emit are specified in `references/templates.md` — read that file before writing,
and reuse its skeletons verbatim so the doc stays consistent. The arc is:

1. **Product Definition** — problem statement, target users, success criteria.
2. **Competitor Inventory** — primary, secondary, reference products.
3. **Deep Research (Kimi role).** For each competitor capture personas, features, pricing,
   navigation, user journeys, positioning. Emit a **Feature Matrix**, **Persona Matrix**,
   **Navigation Matrix**.
   > **Gate 1** — Do we know who buys, who uses, why they buy, why they leave? If not, dig more.
4. **Synthesis (Codex role).** Produce a Unified Domain Model, Entity List, Permissions
   Model, Workflow Model, and a *candidate* MVP.
   > **Gate 2** — Does every feature map to a persona, a workflow, and an entity? If not, refine.
5. **Sentiment — per competitor (Last30Days role).** For each, capture Loves, Complaints,
   Missing Features, Feature Requests, Pricing Concerns. Emit a **Complaint Matrix**.
   > **Gate 3** — Are the top customer pains identified? If not, continue.
6. **Sentiment — comparisons.** Run A-vs-B, A-vs-C, B-vs-C. Capture Switching Reasons,
   Retention Reasons, Differentiators. Emit a **Switching Matrix** and **Opportunity Matrix**.
   > **Gate 4** — Can we explain why users switch, stay, and pay? If not, continue.
7. **Product discovery (Printing Press role).** Per competitor: screens, navigation,
   workflows, domain objects, journeys. Emit a **Unified Screen Inventory** and **Unified
   Workflow Inventory**.
   > **Gate 5** — Are core screens and workflows identified? If not, continue.
8. **Technical discovery.** Capture APIs, SDKs, integrations, docs, public interfaces. Emit a
   **Technical Landscape Summary**.
   > **Gate 6** — Do we understand ecosystem expectations? If not, continue.
9. **Master Synthesis.** Fold everything into Unified Personas, Domain Model, Navigation,
   Workflows, and Feature Matrix.
10. **MVP Reduction Exercise.** Remove ~50% of planned features and ask: *can we still deliver
    80% of customer value?* Repeat until the answer becomes **No**. What remains is the MVP.
    This is the heart of the framework — be ruthless and show your cuts.
11. **Final Recommendation.** MVP · Phase 2 · Phase 3 · Risks · Open Questions.
    > **Final Discovery Gate** — Can the MVP be explained on one page *without mentioning any
    > competitor*? If not, discovery is incomplete.

When the Final Discovery Gate passes, present `discovery.md` and ask for explicit approval
before touching `build.md`.

## Building `build.md`

**Only after `discovery.md` is approved.** This is the build brief; use the section skeleton
in `references/templates.md`. Sections: Product Summary · Personas · Domain Model · Navigation
· Workflows · Screen Inventory · UX Principles · Design Specification · Golden Screen
Specification · Component Inventory · Mobile Experience · Desktop Experience · Technical
Constraints · Acceptance Criteria.

`build.md` describes *what* to build, not *how* to code it. Leave framework/stack choices to
the implementation phase unless the user has already fixed them (e.g. a project CLAUDE.md that
pins the stack — respect it and record it under Technical Constraints).

## Output format

Write both files as Markdown in the user's working folder. If the user asks for a polished
deliverable (Word/PDF), convert *after* the Markdown is approved using the docx/pdf skills —
but the Markdown remains the source of truth.

## Worked example (the canonical one)

```
TARGET_PRODUCT        = Self-hosted WhatsApp Operations Hub
PRIMARY_COMPETITORS   = Wati, Respond.io, Interakt
SECONDARY_COMPETITORS = Front, Intercom, Help Scout
REFERENCE_PRODUCTS    = WhatsApp Web, Telegram Web, HubSpot, Pipedrive
SUCCESS_CRITERIA      = Smallest product delivering ~80% of leaders' value
RESEARCH_DEPTH        = Deep
Final outputs         = discovery.md, build.md — nothing else
```
