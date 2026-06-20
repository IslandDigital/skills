# Templates — discovery.md, build.md, and all matrices

Reuse these skeletons verbatim so output stays consistent across runs. Fill cells with
researched values and a source link/footnote; leave `—` for genuinely unknown cells rather
than guessing.

## Confidence + gate block (paste at every decision gate)

```markdown
> **Gate N verdict:** PASS | NEEDS MORE
> **Confidence:** 0–100%
> **Open questions:** ...
> **Assumptions:** ...
> **Risks:** ...
```

---

## discovery.md — full skeleton

```markdown
# Discovery — <TARGET_PRODUCT>

## Product Definition
- **Problem statement:**
- **Target users:**
- **Success criteria:**

## Category Boundary (Phase 0)
- **Core problem:**
- **Primary user:**
- **Primary workflow:**
- **Out of scope:**
<gate 0 block>

## Competitor Inventory
- **Primary:**
- **Secondary:**
- **Reference products:**

## Deep Research (per competitor)
### <Competitor>
- Personas / Features / Pricing / Navigation / User journeys / Positioning
<Feature Matrix> <Persona Matrix> <Navigation Matrix>
<gate 1 block>

## Synthesis
- Unified domain model / Entity list / Permissions model / Workflow model / Candidate MVP
<gate 2 block>

## Sentiment — Per Competitor
<Complaint Matrix>
<gate 3 block>

## Sentiment — Comparisons (A·B·C pairs)
<Switching Matrix> <Opportunity Matrix>
<gate 4 block>

## Product Discovery
<Unified Screen Inventory> <Unified Workflow Inventory>
<gate 5 block>

## Technical Discovery
<Technical Landscape Summary>
<gate 6 block>

## Master Synthesis
- Unified Personas / Domain Model / Navigation / Workflows / Feature Matrix

## MVP Reduction Exercise
- Round 1 cuts (~50%): ... → still 80% value? Y/N
- Round 2 cuts: ... → still 80% value? Y/N
- **Final MVP feature set:**

## Final Recommendation
- **MVP / Phase 2 / Phase 3 / Risks / Open questions**
<Final Discovery Gate block>
```

---

## Matrix templates

**Feature Matrix** — features as rows, competitors as columns; cell = ✓ / partial / ✗ / notes.

| Feature | Comp A | Comp B | Comp C | Notes |
|---------|--------|--------|--------|-------|

**Persona Matrix** — persona × (goals, jobs-to-be-done, which competitors serve them).

| Persona | Goals | Key JTBD | Served by |
|---------|-------|----------|-----------|

**Navigation Matrix** — top-level nav per competitor (reveals their mental model).

| Nav area | Comp A | Comp B | Comp C |
|----------|--------|--------|--------|

**Complaint Matrix** — per competitor sentiment.

| Competitor | Loves | Complaints | Missing | Requests | Pricing concerns |
|------------|-------|------------|---------|----------|------------------|

**Switching Matrix** — for each pair, why people move.

| Pair | Switching reasons | Retention reasons | Differentiators |
|------|-------------------|-------------------|-----------------|

**Opportunity Matrix** — unmet need × evidence × how big × confidence.

| Opportunity | Evidence | Size signal | Confidence |
|-------------|----------|-------------|------------|

**Unified Screen Inventory** | **Unified Workflow Inventory**

| Screen | Purpose | Seen in | Priority |  · | Workflow | Steps | Persona | Priority |
|--------|---------|---------|----------|    |----------|-------|---------|----------|

**Technical Landscape Summary**

| Competitor | Public API | SDKs | Key integrations | Docs quality | Notable interfaces |
|------------|-----------|------|------------------|--------------|--------------------|

---

## build.md — full skeleton (only after discovery.md approved)

```markdown
# Build — <TARGET_PRODUCT>

## Product Summary
## Personas
## Domain Model
## Navigation
## Workflows
## Screen Inventory
## UX Principles
## Design Specification
## Golden Screen Specification   (the one screen that defines the product; spec it in detail)
## Component Inventory
## Mobile Experience
## Desktop Experience
## Technical Constraints          (record any stack already pinned by the user / project)
## Acceptance Criteria            (testable, measurable)
```
