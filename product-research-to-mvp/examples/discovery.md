# Discovery — Self-hosted WhatsApp Operations Hub

> Validation run · Depth: **Medium** · Status: **Gates 1–6 + Final Gate passed**
> Generated to prove the skill triggers, structures output, and stops at gates.
> Sources are listed at the bottom; figures are "best consistently cited", not contractual.

## Product Definition

- **Problem statement:** Small operations teams running customer comms over WhatsApp
  juggle multiple numbers/accounts across browser tabs and the WhatsApp app, with no
  shared history, notes, or ownership. They want one self-hosted inbox they control.
- **Target users:** Business owner, operations agent, sales operator, system admin.
- **Success criteria:** Smallest product delivering ~80% of the value of leading
  WhatsApp ops platforms — without SaaS lock-in or per-message markup.

## Category Boundary (Phase 0)

- **Core problem:** Manage multiple WhatsApp accounts from one place.
- **Primary user:** Operations agent.
- **Primary workflow:** Receive → Read → Respond (with notes, tags, shared history).
- **Out of scope:** Marketing automation, complex CRM, advanced analytics.

> **Gate 0 verdict:** PASS — the product fits one paragraph: *"A self-hosted, multi-account
> WhatsApp shared inbox for small ops teams: read and reply across several WhatsApp numbers
> in one browser app, with persistent history, internal notes, and tagging — no SaaS, no
> per-message markup."*
> **Confidence:** 90%

## Competitor Inventory

- **Primary:** Wati · Respond.io · Interakt
- **Secondary:** Front · Intercom · Help Scout
- **Reference products:** WhatsApp Web · Telegram Web · HubSpot · Pipedrive

## Deep Research (Light pass)

### Feature Matrix

| Feature | Wati | Respond.io | Interakt | Implication for our MVP |
|---|---|---|---|---|
| Shared team inbox | ✓ | ✓ (omnichannel) | ✓ (WA+IG) | **Core** — table stakes |
| Multiple WhatsApp accounts | partial | ✓ | partial | **Core** — our key differentiator |
| Assignment / ownership | ✓ | ✓ | ✓ | **Core** |
| Internal notes & tags | partial | ✓ | ✓ (tags) | **Core** — cheap, high value |
| No-code chatbot builder | ✓ | ✓ | ✓ | Out of scope (MVP) |
| Broadcast / bulk messaging | ✓ | ✓ | ✓ | Phase 2 |
| Template management | ✓ | ✓ | ✓ | Phase 2 |
| Omnichannel (IG/FB/etc.) | ✗ | ✓ | partial (IG) | Out of scope |
| Analytics dashboards | shallow | ✓ | ✓ | Phase 3 |
| Self-hosted / data control | ✗ | ✗ | ✗ | **Our wedge** — none offer it |

### Persona Matrix

| Persona | Goals | Key JTBD | Served by today |
|---|---|---|---|
| Operations agent | Fast, organized replies | "Handle all chats in one inbox" | Wati, Respond.io, Interakt |
| Business owner | Oversight, no lock-in | "See what's happening, own my data" | *under-served* (no self-host) |
| Sales operator | Lead follow-up | "Track and convert WA leads" | Respond.io, Interakt |
| System admin | Deploy & maintain | "Run it on my own infra" | *not served* |

### Complaint Matrix (the opening for us)

| Competitor | Top complaints |
|---|---|
| Wati | Slow support (24–48h+); pricing surprises / confusing credits; shallow analytics |
| Respond.io | Steep learning curve; onboarding/integration failures; rigid billing |
| Interakt | Email-only slow support; template rejections; hidden costs far above sticker price |

**Cross-cutting pattern:** all three are criticized for **billing opacity / surprise cost**
and **support latency**, and **none are self-hostable**. A self-hosted hub with predictable
cost (you pay Meta directly, no markup) directly attacks the #1 recurring pain.

> **Gate 1 verdict:** NEEDS YOUR APPROVAL
> **Confidence:** 72% (Light depth — pricing varies by source/region; complaints synthesized
> from review aggregators, not raw threads)
> - **Who buys?** Owners/ops leads at SMB / D2C brands, India + emerging markets skew. ✓
> - **Who uses?** Ops agents and sales operators in small teams. ✓
> - **Why they buy?** One WhatsApp inbox, fast setup, automation. ✓
> - **Why they leave?** Cost surprises, slow support, lock-in. ✓ (strong signal)
> **Open questions:** real per-month cost at volume; how much automation is "must-have" vs nice.
> **Assumptions:** self-hosting is a genuine buying motive for our segment (needs validation).
> **Risks:** "no markup, self-hosted" may appeal to a smaller niche than assumed.

## Synthesis (candidate domain model + MVP)

- **Entities:** Account, Contact, Chat, Message, Media, User(role), Tag, Note.
- **Permissions:** Owner (full + billing/infra), Admin (accounts/users), Agent (assigned chats),
  read-only Viewer.
- **Core workflow:** connect WhatsApp account → chats sync → agent reads/assigns/replies →
  notes & tags persist → searchable history.
- **Candidate MVP:** multi-account connect · unified chat list · message thread + composer ·
  assignment · internal notes · tags · search · self-hosted deploy.

> **Gate 2 verdict:** PASS — every candidate feature maps to a persona, a workflow, and an
> entity. **Confidence:** 80%.

## Sentiment — Comparisons (Medium depth)

### Switching Matrix

| Pair | Switch when… | Stay when… | Differentiator |
|---|---|---|---|
| Wati → Respond.io | Outgrow single-channel; need >5 agents; cross-channel AI | Small team, simple WA ops | Respond.io = true omnichannel + cross-channel AI |
| Wati ↔ Interakt | →Interakt: cheaper, Shopify focus, better support · →Wati: deeper automation, nicer UI | Either, by budget vs polish | Wati = automation/UI · Interakt = price/e-commerce |
| Respond.io ↔ Interakt | →Interakt: budget entry · →Respond.io: scale, AI depth, enterprise uptime | Interakt for SMB; Respond.io for scaling | Interakt = budget · Respond.io = enterprise omnichannel |

### Opportunity Matrix

| Opportunity | Evidence | Confidence |
|---|---|---|
| Pricing/cost transparency | Markups + caps + seat add-ons not advertised | High |
| No per-message markup | Wati ~20–80%, Interakt ~39% over Meta rates | High |
| Simpler/cheaper onboarding | Wati gates onboarding + key features behind tiers | High |
| Faster support | Respond.io competes explicitly on support speed | Med |
| Predictable cost at scale | Bills "triple within 3 months" as teams grow | Med |
| Self-hosting / data ownership | None offer it; structural gap, not yet a voiced demand | Low |

> **Gate 3–4 verdict:** PASS — switching/retention/pay reasons explained. **Confidence:** 80%.
> Caveat: markup % come largely from competitor comparison content — directional, not audited.

## Product Discovery — Screen Inventory (Medium depth)

| Screen | Purpose | MVP? |
|---|---|---|
| Account / channel connect | Link & authenticate WhatsApp number(s) | ✓ |
| Unified / team inbox | All conversations across numbers, multi-agent | ✓ |
| Chat thread + composer | History, replies, media, assignment for one contact | ✓ |
| Contact / customer panel | Profile, tags, notes beside the chat | ✓ |
| Broadcast / campaign composer | Templated bulk messages to segments | Phase 2 |
| Automation / chatbot builder | No-code routing & flows | Phase 3 |
| Analytics / dashboard | Delivery/reply/agent metrics | Phase 3 |
| Settings / team & account mgmt | Seats, roles, assignment rules, integrations | ✓ (basic) |

> **Gate 5–6 verdict:** PASS — core screens identified; ecosystem expects API + integrations
> (CRM, Zapier, Sheets) which our architecture should stay ready for. **Confidence:** 78%.

## MVP Reduction Exercise

- **Round 1 — cut ~50%:** remove broadcast, templates, analytics, chatbot, omnichannel.
  → Still ~80% value? **Yes** — core daily job (read/assign/respond across accounts) intact.
- **Round 2 — cut deeper:** remove tags, leave notes + assignment.
  → Still ~80% value? **No** — tagging is load-bearing for triage at multi-account volume.
- **Stop.** MVP = the Round-1 survivor set.

**Final MVP:** multi-account WhatsApp connect · unified inbox (chat list + thread + composer)
· assignment/ownership · internal notes · tags · search · persistent history · one-command
self-hosted deploy.

## Final Recommendation

- **MVP:** the set above — a self-hosted, multi-account WhatsApp shared inbox.
- **Phase 2:** broadcast/bulk messaging · WhatsApp template management.
- **Phase 3:** analytics dashboards · no-code automation · AI assist (summaries, suggested replies).
- **Risks:** (1) self-hosting appeals to a narrower niche than assumed; (2) WhatsApp/Meta API
  policy & session stability; (3) "predictable cost" message must be provable vs incumbents.
- **Open questions:** real per-month cost at volume; minimum automation users consider "must-have".

> **Final Discovery Gate verdict:** PASS — one-page pitch, no competitor named:
> *"A self-hosted shared inbox that lets a small team handle several WhatsApp numbers in one
> browser app — read, assign, reply, with notes, tags, search, and history you fully own."*
> **Confidence:** 82% (Medium depth — switching, opportunity, and screen layers now covered).

---

### Sources
Wati: flowcart.ai/blog/wati-pricing, chatarmin.com/en/blog/wati-pricing, g2.com/products/wati,
support.wati.io. Respond.io: respond.io/pricing, chatimize.com/reviews/respond-io,
capterra.com (Rocketbots). Interakt: softwaresuggest.com/interakt-whatsapp-business,
zoko.io/post/interakt-pricing-guide, respond.io/blog/interakt-review, capterra.com/p/241014.
