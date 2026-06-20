# Build — Self-hosted WhatsApp Operations Hub

> Generated from approved `discovery.md` (Medium depth). This is the build brief — *what*
> to build, not *how* to code it. Stack choices already pinned by the project are recorded
> under Technical Constraints.

## Product Summary

A self-hosted, multi-account WhatsApp shared inbox for small operations teams. Connect several
WhatsApp numbers, then read, assign, and reply to every conversation in one browser app — with
internal notes, tags, search, and persistent history the business fully owns. The wedge:
predictable cost (pay Meta directly, no per-message markup) and no SaaS lock-in — the two
pains incumbents (Wati, Respond.io, Interakt) are most criticized for.

## Personas

- **Business owner** — oversight and data ownership; "see what's happening, own my data."
- **Operations agent** — daily driver; "handle all chats in one inbox, fast."
- **Sales operator** — lead follow-up; "track and convert WhatsApp leads."
- **System administrator** — deploy & maintain; "run it on my own infra in minutes."

## Domain Model

Entities: **Account, Contact, Chat, Message, Media, User(role), Tag, Note.**
Relationships: Account → Contacts/Chats/Messages; Contact → Chats/Notes/Tags; Chat →
Messages/Notes/Tags; Message → Media; User → Roles.

## Navigation

Top level: Dashboard · Accounts · Chats (inbox) · Contacts · Settings · System Health.
Primary surface is **Chats**: account selector · chat list · message thread · composer ·
contact panel.

## Workflows

1. **Connect account** — admin links a WhatsApp number, session persists across restarts.
2. **Receive → Read → Respond** — message arrives, lands in unified inbox, agent opens thread,
   replies; appears in browser within ~1s.
3. **Assign & own** — route a chat to an agent; ownership visible to the team.
4. **Annotate** — add internal notes and tags to a chat/contact for triage.
5. **Find** — search across chats, contacts, and message history.

## Screen Inventory (MVP)

Account/channel connect · Unified team inbox · Chat thread + composer · Contact panel ·
Basic settings (seats, roles, assignment rules). *(Broadcast composer → Phase 2; automation
builder + analytics → Phase 3.)*

## UX Principles

Familiar (WhatsApp Web / Telegram Web mental model) · fast (sub-second message render) ·
low-friction onboarding (connect a number in minutes) · keyboard-friendly for high-volume
agents · nothing hidden behind upsell tiers.

## Design Specification

Three-pane inbox (list · thread · contact panel), persistent left nav, light/dark support,
unread and assignment indicators in the chat list, presence/typing where available. Keep the
visual language clean and operational — this is a work tool, not a marketing surface.

## Golden Screen Specification — the Inbox (`/chats`)

The defining screen. Layout: **account selector** (switch/aggregate numbers) → **chat list**
(search, unread count, assignee avatar, last-message preview, tag chips) → **message thread**
(history, media, status ticks, composer with quick replies and attachments) → **contact
panel** (profile, tags, notes, recent chats). Real-time: new messages, typing, read receipts,
and assignment changes update live without refresh. Success = an agent can triage and reply to
any conversation across all accounts without leaving this screen.

## Component Inventory

AccountSelector · ChatList + ChatListItem · MessageThread · MessageBubble (in/out, status) ·
Composer (text, attachment, quick-reply) · ContactPanel · NoteList · TagPicker · SearchBar ·
AssignmentControl · ConnectionStatusBadge · Toast/Notifications.

## Mobile Experience

Responsive, single-pane-at-a-time navigation (list → thread → contact via push/back). Priority
actions: read, reply, assign. Broadcast/automation are out of scope on mobile for MVP.

## Desktop Experience

Full three-pane inbox, keyboard shortcuts (next/prev chat, reply, assign, search), multi-account
aggregation visible at once. Target: 100+ concurrent browser sessions.

## Technical Constraints

Pinned by project PRD (do not deviate): React + TypeScript (strict) + Vite + Tailwind ·
FastAPI + SQLAlchemy + Alembic · native WebSockets · Baileys worker for WhatsApp · SQLite ·
MinIO for media · JWT auth · Docker Compose. **Non-goals:** no PostgreSQL/Redis/Kafka/
RabbitMQ/Kubernetes, no multi-tenancy, no cloud lock-in. Architecture must stay ready for
future AI extensions (summaries, sentiment, lead classification, suggested replies).

## Acceptance Criteria

- Messages appear in the browser within **1 second**.
- WhatsApp sessions **survive container restart**.
- Media **persists across deployments**.
- Supports **20+ active accounts** and **100+ browser sessions**.
- Fresh VPS → fully operational within **5 minutes** of `docker compose up -d` (auto bootstrap:
  DB, bucket, migrations — no manual steps).
- An agent can connect an account, receive, assign, note/tag, search, and reply — all from the
  inbox — without touching the WhatsApp app.
