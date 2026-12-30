# 03 · Options: Break types on the solution spectrum

> **SYNTHETIC DATA.** Every name and number below is invented for the FDE training exercise
> (Day 4, Try it 1). Inputs come from [`../01-discovery/README.md`](../01-discovery/README.md) and
> [`../02-value/README.md`](../02-value/README.md). Markers: **S** said, **M** measured, **A** assumed.

Increment covered: **1.8** start: a rung for each break type (draft v0.1, 2026-12-30).
Still to come: the options trade-off matrix for A, B and C (1.8, Day 5), which this table feeds.

## The spectrum and the three facts every placement must respect

| Rung | Name | Example |
|-----:|------|---------|
| 1 | SaaS copilot | Bought and configured assistant |
| 2 | Managed AWS | Bedrock Knowledge Bases, Bedrock Agents |
| 3 | Workflow | Step Functions, Bedrock Flows |
| 4 | Agent framework | LangGraph or Strands on AgentCore |
| 5 | Custom build | Our own services and code |

Rule: move right only when the rung on the left cannot meet the success criteria.

Every placement must fit: (1) **the workload**: ~1,200 breaks a day, ~22 min each, ~35% escalated
(S); (2) **the reach**: read-only trade and SSI lookups, confirmation files, the SOP wiki, and a
Settlement Core with batch files only (S); (3) **the guardrail**: unapproved writes = 0.
Rung 1 is ruled out for every type that drafts or prepares a correction: no SaaS product offers the
custom approval flow, two-approver rule or 18:00 batch file that compliance requires.

---

## Try it 1: place the six break types

### Steps 01–03: share, input and path

| # | Break type | Share (S, deck) | ~Per day | Input | Path |
|---|------------|----------------:|---------:|-------|------|
| 1 | SSI mismatch | 28% | 336 | **Structured**: SSI fields on the confirmation vs the SSI database record | **Fixed**: compare fields → check for a recent SSI change → propose correction or chase → approval |
| 2 | Missing or wrong allocation | 20% | 240 | **Structured** block and allocation records, plus free-text front-office instructions | **Fixed for half** (matches standing allocation instructions); **handoff for half** (front office must rebook) (S, ops lead) |
| 3 | Price or quantity mismatch | 17% | 204 | **Semi-structured**: confirmation PDF (needs extraction) vs the booking (structured); sometimes an email thread | **Mostly fixed**: extract → compare fields with tolerance rules → decide which side is wrong → draft chase. **Search** when the cause is buried in email history |
| 4 | Unmatched confirmation | 15% | 180 | **Structured**: confirmation status and age | **Fixed**: timed reminder chase, escalate if no reply (S, ops lead: "mostly a reminder chase") |
| 5 | Insufficient securities | 11% | 132 | **Structured** positions, but the decision needs market context | **Judgement**: borrow, partial settle or shape; "needs a trader decision" (S, ops lead) |
| 6 | Corporate-action impact | 9% | 108 | **Free text**: event notices, terms, entitlement rules | **Search and judgement**: "every event is different" (S, ops lead) |

### Steps 04 and 05: lowest rung that could work, with a one-line reason

| # | Break type | First thought (where it came from) | **Lowest rung** | One-line reason | Moved lower? |
|---|------------|-------------------------------------|-----------------|-----------------|:------------:|
| 1 | SSI mismatch | Agent (Day 3 lean: option C for the whole slice) | **3 · Workflow**, calling a rung 2 knowledge base for the cited SOP | Comparing two sets of SSI fields is a rule, not language, and the steps can be drawn in advance; the model only drafts the chase | **Yes** (4 → 3) |
| 2 | Missing or wrong allocation | Workflow, agent for the routine half (discovery synthesis) | **3 · Workflow** for the routine half; rebooks stay human | Routine splits match a fixed rule against standing instructions; the other half is a handoff to the front office that no rung removes | **Yes** (4 → 3) |
| 3 | Price or quantity mismatch | Extraction + agent proposal (discovery synthesis; Day 3 lean C) | **3 · Workflow** with an extraction step (Textract or a model) and a model step to draft | Once fields are extracted, the comparison is a rule with tolerances; the path is fixed for most cases, and a fixed path is easier to prove to compliance | **Yes** (4 → 3) |
| 4 | Unmatched confirmation | Rule / workflow, not an agent (discovery synthesis) | **Below the spectrum: a rule** (scheduled reminder with a template); rung 3 only if reminders need tailoring | A timer and a template need no model at all; the confirmation platform may already have a chaser (unknown → platform owner) | **Yes** (3 → rule) |
| 5 | Insufficient securities | Human, with SOP support (discovery synthesis) | **2 · Managed AWS**: knowledge base answers with citations; **no actions** | The decision belongs to a trader; the analyst needs the right SOP fast, not a proposal | No |
| 6 | Corporate-action impact | Human + SOP support; agent later at most (discovery synthesis) | **2 · Managed AWS**: knowledge base answers with citations; **no actions** | Every event is different and an error is costly; at ~108 a day the saving from an agent loop is too small to pay for its testing and security burden | No |

**Done-when check:** every type has a rung and a reason; **four** are placed lower than first thought
(1, 2, 3 and 4). No break type needs rung 4 or 5 on today's evidence. Rung 5 is still needed, but for
an integration, not a break type: no product writes Settlement Core's 18:00 batch file, so the
batch file builder and the approval gate are custom (build the integration and controls, buy the rest).

### Step 06: the placement I am least sure of

**Price or quantity mismatch (#3), at rung 3.**

- *Why it might belong at rung 4:* when the confirmation and the booking disagree and the cause is
  in a free-text email thread ("we amended the order by phone"), the next step is a search, not a
  fixed branch. That is the case the deck says an agent is for.
- *Why I kept it at rung 3:* the ops lead's last case was solved by a fixed path (compare, chase,
  re-confirm), and the RPA failure was about PDF layouts, which extraction fixes, not about judgement.
- *How to settle it:* when tagging the 300 historical tickets, mark each price/qty break as
  "fields decide it" or "needed the email trail". **If more than ~30% need the email trail (A), test
  a rung 4 branch for that subset only**, behind the same approval gate.

---

## What this means for Day 5

| Option (project doc) | Rung | Break types it fits on this evidence |
|----------------------|------|--------------------------------------|
| A. Knowledge-base copilot (assistive, no actions) | 2 | Insufficient securities, corporate actions (20%); SOP support for every type |
| B. Deterministic workflow (Step Functions or Flows with model steps) | 3 | SSI mismatch, routine allocations, price/qty (55% with allocations; **45% = the pilot slice**) |
| C. Agent with approval gate (LangGraph on AgentCore) | 4 | None outright; possibly the email-trail subset of price/qty |
| No model | rule | Unmatched confirmations (15%) |

**Change to the Day 3 lean.** The to-be map in `02-value` assumed option C. This placement says the
pilot slice fits **option B**, with option A as the SOP layer underneath, and option C kept for the
subset that turns out to need a search. Day 5 has to show C is worth its extra cost and control
burden before it can be preferred. Expected knock-ons once confirmed:

- **Token model (1.7):** a workflow makes a fixed, small number of model calls per break; an agent
  loop makes more. The ₹5 run-cost placeholder may be high for B.
- **To-be map:** the steps stay the same, and so do the three human approvals; only "copilot picks tools and
  steps" becomes "fixed steps, model classifies and drafts".
- **Sprint 2:** the project plan builds a LangGraph agent. If B is preferred, the agent work can
  focus on the price/qty email-trail branch.

### Open questions from this exercise

| Question | Answers it | Owner |
|----------|-----------|-------|
| Share of price/qty breaks that need the email trail | Tag 300 historical tickets | Me + ops lead |
| Does the confirmation platform already send reminders? | Placement of #4 | Confirmation platform owner (to find) |
| Can static data take SSI corrections faster than weekly? | Root cause of #1 | Static data team lead |
| Are standing allocation instructions held anywhere structured? | Routine half of #2 | Front office / ops lead |
