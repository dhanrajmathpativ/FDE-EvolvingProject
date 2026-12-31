# 03 · Options: Break types on the solution spectrum

> **SYNTHETIC DATA.** Every name and number below is invented for the FDE training exercise
> (Day 4, Try it 1). Inputs come from [`../01-discovery/README.md`](../01-discovery/README.md) and
> [`../02-value/README.md`](../02-value/README.md). Markers: **S** said, **M** measured, **A** assumed.

Increment covered: **1.8** start: a rung for each break type (draft v0.1, 2026-12-30).
Still to come: the options trade-off matrix for A, B and C (1.8, Day 5), which this table feeds.
Increment **1.7** added (2026-12-31): [token cost model for A, B and C](#cost-model-17-tokens-only)
(Day 4, Try it 2 and 3).
Increment **1.8** added (2026-12-31): [weights, scored matrix and recommendation](#options-trade-off-matrix-18)
(Day 5, Labs 1, 3 and 4).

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

---

## Cost model (1.7): tokens only

> Draft v0.1, 2026-12-31. **Model tokens only.** Recomputed by
> [`scripts/cost_model.py`](../../scripts/cost_model.py) (standard library, reads the data pack):
> `python3 scripts/cost_model.py` prints every table below. Change an input there and rerun; do not
> edit the numbers by hand. Markers: **S** said, **M** measured on the data pack, **A** assumed.

### Which service each option uses

| Option | AWS service | What makes up a break's token bill |
|--------|-------------|------------------------------------|
| A. Knowledge-base copilot | **Bedrock Knowledge Bases** (`RetrieveAndGenerate`, with a session) | The analyst asks questions. Each question costs a query embedding and one generation over 5 retrieved chunks. Follow-up questions also cost a rephrase call. No actions and no drafts |
| B. Deterministic workflow | **Bedrock Flows** (prompt nodes, KB node, Lambda nodes for lookups and rules) | A fixed set of calls: classify (small) → extract PDF fields, price/qty only (small) → KB retrieve → propose with SOP citation (large) → draft chase (large, when one is needed). The field comparison is a rule in Lambda, so it costs no tokens |
| C. Agent with approval gate | **Bedrock Agents** (action groups + associated KB, return of control for approval) | An orchestration loop. Every turn re-sends the agent template, instructions and tool schemas, plus a scratchpad that grows by one tool result per turn. The model writes a rationale and a tool call each turn, then a proposal and draft at the end |

In all three, **unmatched confirmations (15%) never reach a large model**. In B and C they are classified once
and handed to the reminder rule (see Try it 1). In A an analyst can still ask about them.

> The Day 5 table above lists C as "LangGraph on AgentCore". For this estimate C is costed as a
> **Bedrock Agent**: managed orchestration and no framework code, but the same loop-shaped token bill.
> The loop structure would be similar on AgentCore, so this cost holds for either.

### Assumptions (every input has a source)

| # | Input | Value | Source |
|---|-------|-------|--------|
| V1 | Breaks per day, desk | 1,200 | S, ops dashboard / Day 2 deck |
| V2 | Working days per month | 22 | A, Day 4 deck |
| V3 | Break-type mix | SSI 28 · alloc 20 · price/qty 17 · unmatched 15 · insuff. sec. 11 · corp. action 9% | S, deck; **M** data pack matches exactly |
| V4 | Pilot slice | SSI + price/qty = 45% → 540 a day | S, deck shares |
| V5 | Price/qty breaks needing the email trail | **24%** | **M**, `needed_email_trail` (12 of 51) |
| V6 | Escalated breaks | 35% | S, ticket tags; **M** 35% in the data pack |
| V7 | USD → INR | ₹83.5 | A, same fixed rate as the data pack |
| T1 | Break record sent to the model (core fields, **no eval labels**) | **140 tokens** | **M**, mean JSON size of 300 breaks ÷ 3.5 chars/token |
| T2 | Trade record (lookup result) | **190 tokens** | **M**, mean of 5,000 trades |
| T3 | SSI record (lookup result) | **220 tokens** | **M**, mean of 225 SSI rows (account number masked) |
| T4 | Retrieved SOP per retrieval | 1,500 tokens = 5 chunks × 300 | A, Bedrock KB default fixed-size chunking and `numberOfResults`; real SOPs (`sops/`) not yet in the pack |
| T5 | Confirmation PDF as text | 1,500 tokens | A; no PDFs in the pack yet |
| T6 | Email thread (when needed) | 4,000 tokens | A; no `emails/` in the pack yet |
| T7 | Tokens per character | 3.5 chars per token for JSON and IDs (prose ~4) | A, Day 4 deck rule of thumb, adjusted for JSON |
| P1 | **Small model**: Claude Haiku 4.5 | $1.00 in · $5.00 out · $1.25 cache write · $0.10 cache read per 1M | A, Bedrock on-demand list price; **check in the Pricing Calculator for the approved region** |
| P2 | **Large model**: Claude Sonnet 4.5 | $3.00 in · $15.00 out · $3.75 cache write · $0.30 cache read per 1M | A, as P1 |
| P3 | Embeddings: Titan Text Embeddings V2 | $0.02 per 1M input | A, as P1 |
| P4 | Region | ap-south-1 via APAC cross-region inference (data stays in the approved geography, G4) | A; InfoSec (Arjun Mehta) to confirm. A geo-profile premium is tested below (+10%) |
| C1 | Prompt-cache minimum prefix | Sonnet 4.5: 1,024 tokens. Haiku 4.5: 4,096 tokens | A, model documentation |
| C2 | Cache hit rate on a stable prefix | 90% (10% of calls pay the cache write) | A: 1,200 breaks over two ~8 h shifts is ~1.25 a minute, which keeps a 5-min TTL warm; gaps and the shift change cause misses |
| C3 | Cache support per service | A: none (`RetrieveAndGenerate` has no cache points). B: cache points on Flows prompt nodes. C: prompt caching on the agent's orchestration prompt | **A: verify B and C** for the chosen model; the "caching off" line below covers the case where either is missing |
| R1 | Reasoning tokens | Billed at the **output** price | Model pricing |

### Step tokens per call

**Option A, Bedrock Knowledge Bases.** 80% of breaks × 3 questions = **2.4 questions per break** (A, Day 4 deck).

| Step | Model | Calls / break | Input | Cached | Output | Reasoning | Why |
|------|-------|-------------:|------:|------:|------:|---------:|-----|
| Embed query | Titan V2 | 2.4 | 40 | n/a | n/a | n/a | KB retrieval |
| Rephrase follow-up (Q2, Q3) | Sonnet 4.5 | 1.6 | 915 | 0 | 60 | 0 | A KB session rewrites follow-ups using the history |
| Generate cited answer | Sonnet 4.5 | 2.4 | 2,710 = template 600 + break 140 + SOP 1,500 + question 60 + history ~410 | 0 | 350 | 0 | Answer with citations |
| **Per break** | | **4.0** | **~8,000** | **0** | **~940** | **0** | |

- **Cache: none.** The only stable text is a ~600-token template, below the 1,024 minimum. Retrieved chunks
  differ on every question.
- **Reasoning: off.** Answering from cited passages needs careful reading, not multi-step planning.

**Option B, Bedrock Flows.** Fixed path; the large model writes, it does not decide.

| Step (Flows node) | Model | Calls / break | Fresh input | Cached prefix | Output | Reasoning | Why |
|-------------------|-------|-------------:|-----------:|-------------:|------:|---------:|-----|
| Classify and route | Haiku 4.5 | 1.00 | 1,440 = instructions 800 + 6-label examples 500 + break 140 | 0 (below 4,096) | 80 | 0 | Small model for six fixed labels (deck) |
| Extract confirmation PDF fields | Haiku 4.5 | 0.17 (price/qty) | 2,000 = instructions 500 + PDF 1,500 | 0 | 200 | 0 | JSON fields for the Lambda rule compare |
| Summarise email trail | Haiku 4.5 | 0.04 (24% of price/qty) | 4,500 | 0 | 300 | 0 | Fixed step, not a search |
| KB retrieve SOP | Titan V2 | 0.85 | 40 | n/a | n/a | n/a | Skipped for unmatched |
| Propose resolution, cite SOP | Sonnet 4.5 | 0.85 | 1,930–2,150 = break 140 + trade 190 + SSI 220 (SSI only) + rule result 100 + SOP 1,500 | **2,000** instructions + policy | 400 | 0 | The rule's result is explained and cited |
| Draft counterparty message | Sonnet 4.5 | 0.55 (SSI 85%, price/qty 90%, alloc 50%, insuff./CA 30%, unmatched 0%) | 600 facts | **1,500** tone guide + 3 approved examples | 350 | 0 | Tone and accuracy matter (deck) |
| **Per break** | | **2.6** | | | | | |

- **Cache:** the large-model prefixes are fixed and come first (static first, dynamic last). Classify cannot
  be cached on Haiku 4.5 because its prefix is below the 4,096-token minimum.
- **Reasoning: off by design.** The field comparison is a rule, so thinking tokens would pay for a
  decision the workflow has already made. The sensitivity table prices turning it on.

**Option C, Bedrock Agents.** One orchestration call per tool call, plus a final turn. The loop is capped at 8.

| Break type | Tool calls (in order) | Turns | + escalated (35%) |
|------------|-----------------------|------:|------------------:|
| SSI mismatch | trade, SSI, SSI history, SOP (KB) | 5 | +2 |
| Price/qty (76%) | trade, confirmation PDF, SOP | 4 | +2 |
| Price/qty with email trail (24%) | trade, confirmation PDF, **email search 4,000**, SOP | 5 | +2 |
| Allocation | trade, allocations, SOP | 4 | +2 |
| Insufficient securities | positions, SOP | 3 | +2 |
| Corporate action | event notice, SOP, SOP | 4 | +2 |
| Unmatched confirmation | none: one Haiku classify, then the reminder rule | 1 | 0 |

| Per orchestration turn | Tokens | Priced as |
|------------------------|-------:|-----------|
| Agent template 1,500 + instructions 1,000 + 7 action-group schemas 1,500 | **4,000** | Cached prefix (90% read / 10% write) |
| Break input + scratchpad (grows by rationale 250 + call 80 + tool result per turn) | 140 → ~3,800 by the final turn | Fresh input |
| Rationale ("thought" before each tool call) | 250 | **Reasoning**, output price |
| Tool call / final proposal + draft | 80 / 750 | Output |

- **Cache matters most here.** The 4,000-token prefix is re-sent on every turn: about 400M cached tokens a month.
- **Reasoning is relevant.** The agent chooses the next tool, and that choice is what we pay for.

### Monthly tokens and cost, desk volume (1,200 a day × 22 = 26,400 breaks)

| Option | Model | Input (M) | Cache read (M) | Cache write (M) | Output (M) | Reasoning (M) | $ / month |
|--------|-------|---------:|--------------:|---------------:|----------:|-------------:|---------:|
| A | Sonnet 4.5 | 210.4 | 0 | 0 | 24.7 | 0 | 1,002 |
| A | Titan V2 | 2.5 | | | | | 0.05 |
| **A** | **total** | | | | | | **1,002** |
| B | Haiku 4.5 | 51.7 | 0 | 0 | 3.3 | 0 | 68 |
| B | Sonnet 4.5 | 53.7 | 60.0 | 6.7 | 14.1 | 0 | 415 |
| B | Titan V2 | 0.9 | | | | | 0.02 |
| **B** | **total** | | | | | | **483** |
| C | Sonnet 4.5 | 232.2 | 399.6 | 44.4 | 23.9 | 27.8 | 1,758 |
| C | Haiku 4.5 | 5.7 | 0 | 0 | 0.3 | 0 | 7 |
| C | Titan V2 | 1.0 | | | | | 0.02 |
| **C** | **total** | | | | | | **1,765** |

### Compare

| | A · Knowledge Bases | B · Flows | C · Agents |
|---|---:|---:|---:|
| Model calls per break (desk mix) | 4.0 | **2.6** | 4.4 (5–6 on in-scope types) |
| $ per break, desk mix | $0.038 | **$0.018** | $0.067 |
| **₹ per break, desk mix** | ₹3.17 | **₹1.53** | ₹5.58 |
| **₹ per break, pilot slice** (SSI + price/qty) | ₹3.17 | **₹2.00** | ₹7.19 |
| $ per month, desk | $1,002 | **$483** | $1,765 |
| $ per month, pilot slice (540 a day) | $451 | **$285** | $1,023 |
| $ per year, desk | $12,000 | **$5,800** | $21,200 |
| ₹ per year, desk | ₹1.00M | **₹0.48M** | ₹1.77M |
| Drafts and prepares corrections? | No | Yes, with approval | Yes, with approval |

| ₹ per break by type | A | B | C |
|---|---:|---:|---:|
| SSI mismatch | 3.17 | 1.87 | 7.11 |
| Allocation | 3.17 | 1.58 | 5.89 |
| Price/qty | 3.17 | 2.22 | 7.32 |
| Unmatched confirmation | 3.17 | 0.15 | 0.15 |
| Insufficient securities | 3.17 | 1.45 | 4.63 |
| Corporate action | 3.17 | 1.45 | 7.09 |

### Sensitivity (one input at a time, $ per month, desk)

| Change | A | B | C |
|--------|---:|---:|---:|
| Base case | 1,002 | 483 | 1,765 |
| Prompt caching off (service does not support it) | 1,002 (+0%) | 640 (+32%) | 2,811 (+59%) |
| Cache hit rate 50% instead of 90% | 1,002 (+0%) | 575 (+19%) | 2,378 (+35%) |
| Retrieved SOP text doubles (10 chunks) | 1,287 (+28%) | 584 (+21%) | 1,966 (+11%) |
| B: extended thinking on "propose" (1,024 budget) | n/a | 828 (+71%) | n/a |
| Small-model steps moved to the large model | n/a | 620 (+28%) | 1,780 (+1%) |
| +10% regional / geo inference price | 1,102 (+10%) | 532 (+10%) | 1,942 (+10%) |
| A: 5 questions per break instead of 3 | 1,670 (+67%) | n/a | n/a |
| C: one extra tool call on every loop | n/a | n/a | 2,262 (+28%) |
| Volume +15% (one year of growth, S) | 1,152 (+15%) | 556 (+15%) | 2,030 (+15%) |

### Reading

1. **B is the cheapest, and the only option that is cheap *and* drafts.** It costs about half of A and a
   quarter of C per break. B makes the fewest calls (2.6), moves classify and extraction onto the small
   model, and sends no growing history.
2. **A is not cheaper than B, even though it does less.** Analysts ask several questions, and each one
   carries 1,500 tokens of retrieved SOP and none of it can be cached. Its cost depends on how many
   questions analysts ask (+67% at 5 questions), and nobody has measured that yet.
3. **C costs about 3.6× B on the pilot slice** (₹7.19 vs ₹2.00). Output is not the driver: every turn
   re-sends a 4,000-token prefix plus a growing scratchpad. Caching is worth ~$1,000 a month to C, so
   **confirm prompt caching works with Bedrock Agents for the chosen model before relying on this number.**
4. **The email-trail subset is a small cost either way.** At 24% (M, below the 30% test threshold) it adds
   about ₹0.12 per price/qty break in B. Sending only that subset to a C branch costs ~₹9.9 per break
   against ~₹2.6 in B: about ₹7.3 more on ~1,060 breaks a month, or about $93 a month. Day 5 should decide this on accuracy and control burden, not tokens.
5. **Every option is cheap next to analyst time.** At ₹20 a minute, C's ₹7.19 is about 22 seconds of
   analyst time. Tokens will not decide the choice; review minutes saved (C1) and wrong proposals (C13)
   will.

### Knock-on to ROI v1 (`02-value`, input I9)

I9 was a placeholder of ₹5 per break: ₹3 for models and retrieval plus ₹2 for platform. Token cost alone, pilot slice:
**B ₹2.00** (below the ₹3 model share), A ₹3.17 (about the same), **C ₹7.19** (above the whole ₹5).
At full run rate (540 a day × 250 days) that is ₹0.27M a year for B against ₹0.41M in the placeholder.
C's ₹0.97M is ~₹0.57M above the model share and would cut ROI v1's net benefit (₹36.4M) by under 2%. Next step: the Client Lead updates I9
once the platform lines (below) are priced.

### Not in this model (add before Day 5)

| Cost line | Option | Note |
|-----------|--------|------|
| Vector store floor (OpenSearch Serverless or S3 Vectors) | A, B, C | Usually the largest fixed line at this volume; the Day 4 deck placeholder is $500 a month |
| Bedrock Flows node transitions | B | Charged per node transition, not per token; ~8 nodes a break |
| Bedrock Guardrails (PII redaction, denied topics, grounding) | A, B, C | Charged per text unit on input and output; needed for G4 and the injection cases |
| KB ingestion embeddings | A, B, C | SOP corpus is small; under $1 a re-sync on Titan V2 |
| Lambda tools, Step Functions or approval UI, CloudWatch logs, Textract (if used for PDFs) | B, C | Logs grow with C's longer traces |
| Evals and golden-set re-runs | A, B, C | A good fit for **batch inference** (no one waits); price at the batch rate |

### Open items for the cost model

| Least certain input | Settles it | Owner |
|---------------------|-----------|-------|
| Real SOP chunk size and how many chunks an answer needs (T4) | Ingest `sops/` into a KB, measure on 20 questions | AI Builder (seat holder) |
| Questions per break in A | Ask shift A for a tally on one day | Ops lead |
| Prompt caching with Bedrock Agents and Flows, and the real hit rate (C2, C3) | `cacheReadInputTokens` in the usage field on 3 sample breaks | AI Builder (seat holder) |
| Agent turns per break (C) | Trace 3 sample breaks through a draft agent | AI Builder |
| Bedrock prices and cross-region profile in the approved region (P1–P4) | Pricing Calculator estimates, one link per option | Solution Architect |

---

## Options trade-off matrix (1.8)

> Draft v0.1, 2026-12-31 (Day 5, Labs 1, 3 and 4). Five criteria, scored 1–5 against the anchors:
> **Fit** (does it move the success criteria?), **Cost** (build + run), **Feasibility** (can this team
> build it in the quarter?), **Adoption** (will analysts and managers use it?), and **Security**
> (data, access, approvals, misuse). The options are scored **as designed above** (A = Bedrock Knowledge
> Bases, B = Bedrock Flows, C = Bedrock Agents), not as their labels. Order: weights were set and locked
> first, then the cells were scored, then the weights were tested.

### Lab 1: weights from the stakeholders (each sums to 100)

Each set reads one stakeholder's priorities from what they said in `01-discovery`. Weights come from the
client, not from us. Three sets come from interviews (**S**). The finance set is a **proxy (A)**: the
sponsor offered an introduction, and the interview has not happened yet.

| Set | Fit | Cost | Feas. | Adopt. | Sec. | Why, in their words |
|-----|----:|-----:|------:|-------:|-----:|---------------------|
| **W1 Sponsor** (Rohan Kapoor, Head of Settlement Ops) | **35** | 20 | 20 | 10 | 15 | Success is "fewer fails, lower cost per break, analysts freed": outcomes first. One-quarter pilot budget, so cost and delivery count. Assumes adoption follows ("analysts would not touch routine breaks"). "No new risk" is a must, but he expects compliance to handle it |
| **W2 Ops lead** (Meera Iyer) | 25 | 5 | 20 | **30** | 20 | "Analysts must stay in control", "drafts we can trust", "one screen instead of four". The RPA bot "broke every time the PDF layout changed", so it has to work reliably. "It's my name on the incident". Cost is not her budget |
| **W3 Compliance** (Farah Siddiqui) | 20 | 10 | 20 | 10 | **40** | "A proposal is fine. An action is not." She needs four-eyes, a full audit trail, a kill switch and data kept in region. Feasibility counts because the audit trail and kill switch have to be built. Fit counts for her reversal and incident metrics |
| **W4 Finance** (business partner, proxy **A**) | 25 | **40** | 15 | 10 | 10 | Holds the loaded rate and the penalty figure; judges the pilot on payback and year-1 spend. **Confirm in the intro meeting** |
| **W0 Agreed (locked)** | **25** | **20** | **20** | **15** | **20** | **Mean of W1–W4, rounded to the nearest 5** (26.25 / 18.75 / 18.75 / 15 / 21.25). Rule chosen before scoring so no one voice dominates. Fit is still the largest single weight; security is lifted by the hard gates G1–G5 |

### Lab 3: scored matrix, with evidence for every cell

Anchors: Fit 1 = barely moves the metrics, 5 = meets or beats every target. Cost 1 = highest of the three,
5 = lowest. Feasibility 1 = needs skills or tools we lack, 5 = comfortable. Adoption 1 = users resist,
5 = users pull it in. Security 1 = large open risks, 5 = small and controlled. **(G)** marks a guess.

**Cost evidence** (the tokens come from the cost model above; the fixed lines and build cost are added here):

| Year 1, ₹M | A · KB | B · Flows | C · Agents | Source |
|------------|------:|------:|------:|--------|
| Model tokens, desk volume | 1.00 | 0.48 | 1.77 | Cost model 1.7 (A) |
| Vector store floor ($500 a month) | 0.50 | 0.50 | 0.50 | A, Day 4 deck placeholder; same KB in all three |
| Flows node transitions (~8 per break) | n/a | ~0.01 | n/a | A, ~211k transitions a month; check in the calculator |
| Build, one-time | **5 (G)** | **10 (G)** | **12** | C = ₹12M (A, Day 3 deck, sized for an agent build). A and B are **guesses**: A has no lookups, drafts, approval gate or batch builder. B has all of them, but a fixed path is cheaper to test than an agent loop. Platform/DevOps to estimate |
| **Year-1 total** | **≈ 6.5** | **≈ 11.0** | **≈ 14.3** | |
| Run cost per pilot-slice break vs C4 baseline ₹440 | ₹3.17 (0.7%) | ₹2.00 (0.5%) | ₹7.19 (1.6%) | Cost model 1.7 |

| Criterion | A · Knowledge Bases | B · Flows | C · Agents |
|-----------|---------------------|-----------|------------|
| **Fit** | **2.** It fixes step 2 only (SOP hunting, ~3 of 12 hands-on minutes, A split in `02-value`); steps 3 and 4 stay manual. Saving all of step 2 takes ~22 min to ~17–19 min (3 min flat, or a quarter if scaled), short of the **C1 floor (≤ 16)**, so the agreed stop rule would fire. It moves C8 and C6 and helps C2 a little; it does nothing for C9, C10 or C10a | **4.** Covers the 45% pilot slice on a fixed path (routine 57%, **M**). Facts, proposal and draft move C1, C9, C10 and C10a; ROI v1's 22 → 11.6 min rests on this design. The 24% of price/qty breaks that need the email trail (**M**) get a summary, not a search. Not 5: no spike yet | **4.** Same coverage as B, plus an email search for the trail subset. That is only ~4% of all breaks (~1,060 a month). Different paths per break make C10 harder to hold steady. Not 5, because the extra fit is small and unmeasured |
| **Cost** | **5.** Lowest year-1 total (≈ ₹6.5M); no integration build. Its tokens per break are higher than B's | **3.** Middle year-1 (≈ ₹11.0M) but the **lowest run cost**: ₹2.00 per break, 2.6 calls | **2.** Highest on both build and run (≈ ₹14.3M; ₹7.19 per break, 3.6× B). Its run cost moves 59% if caching is off. Only ~30% above B, so 2 rather than 1 |
| **Feasibility** | **5.** Managed KB over SOPs in S3; `rag/ingest.py` is already stubbed. The risk is the SOP content ("three versions, two of them out of date"; the wiki owner is unknown), not the build | **4.** Flows prompt nodes, a KB node, and Lambda nodes for read-only lookups and the rule compare. The custom approval gate and 18:00 batch builder are needed in B and C alike. Each step can be tested on its own. Not 5: **Flows in ap-south-1 is unverified** (fallback: Step Functions, same design), and PDF extraction is where the RPA failed (C10a ≥ 97%) | **3.** Bedrock Agents with action groups, plus the same integrations; return of control for approvals. Every path needs evals, and traces must be red-teamed for the 5 injection-style SSI cases and BRK-0011. One FDE, one quarter |
| **Adoption** | **3.** Gives "the right SOP at the right moment" and helps new joiners (C6). But the analyst still uses four screens and two inboxes, so "one screen" and "less chasing" are not met. Low resistance and a low pull | **4.** One screen: facts with sources, cited SOP, proposal and draft, and the analyst approves everything. The steps are the same every time, which suits a team the RPA bot let down, and the sponsor gets routine work taken off the desk. Not 5: trust is untested until the Sprint 2 demo **(G)** | **3 (G).** Same screen, but a different path each time is harder for an analyst to check, and harder for the ops lead to sign under her name. Interviews show no pull for multi-system investigation beyond the email-trail cases |
| **Security** | **5.** Read-only; no actions, no drafts. Touches SOPs and break context only. G1 and G2 hold by design; Guardrails cover PII | **4.** The model never chooses a tool: Lambda runs fixed, read-only lookups. Text injected via an email or confirmation can at worst distort a draft, which an analyst then approves. Suspicious SSI changes go to a rule (escalate to compliance). Each node writes its own audit record (G3). Not 5: it drafts payment-detail changes (G2 needs two approvers), and account numbers sit in the context | **2.** The model picks tool calls, so an injected email (BRK-0011) can steer what it reads next. More data is in reach each turn (SSI with personal data), and longer traces must be masked (no account numbers in logs). Return of control keeps G1 but widens the attack surface. **Would rise to 3** with per-tool IAM, read-only tools only and a red-team pass |

### Weighted totals (score × weight ÷ 100)

| Option | Fit | Cost | Feas. | Adopt. | Sec. | **W0 Agreed** 25/20/20/15/20 |
|--------|----:|-----:|------:|-------:|-----:|-----:|
| A · Knowledge Bases | 2 | 5 | 5 | 3 | 5 | **3.95** |
| B · Flows | 4 | 3 | 4 | 4 | 4 | **3.80** |
| C · Agents | 4 | 2 | 3 | 3 | 2 | **2.85** |

### Lab 4: does the ranking survive other weights?

| Weight set (fit / cost / feas / adopt / sec) | A | B | C | Leader |
|----------------------------------------------|---:|---:|---:|--------|
| **W0 Agreed** 25 / 20 / 20 / 15 / 20 | **3.95** | 3.80 | 2.85 | A, by 0.15 (tie) |
| W1 Sponsor 35 / 20 / 20 / 10 / 15 | 3.75 | **3.80** | 3.00 | B, by 0.05 (tie) |
| W2 Ops lead 25 / 5 / 20 / 30 / 20 | 3.65 | **3.95** | 3.00 | **B**, by 0.30 |
| W3 Compliance 20 / 10 / 20 / 10 / 40 | **4.20** | 3.90 | 2.70 | **A**, by 0.30 |
| W4 Finance (proxy) 25 / 40 / 15 / 10 / 10 | **4.05** | 3.60 | 2.75 | **A**, by 0.45 |
| Deck base 30 / 20 / 20 / 15 / 15 | 3.80 | 3.80 | 2.95 | Tie |
| Equal 20 / 20 / 20 / 20 / 20 | **4.00** | 3.80 | 2.80 | A, by 0.20 |
| Fit-heavy 45 / 10 / 15 / 15 / 15 | 3.35 | **3.90** | 3.20 | **B**, by 0.55 |

**Score sensitivity (W0 weights, one cell at a time):**

| Change | A | B | C | Leader |
|--------|---:|---:|---:|--------|
| Base | 3.95 | 3.80 | 2.85 | A (tie) |
| B cost 3 → 4 (build comes in near A's) | 3.95 | **4.00** | 2.85 | B |
| B feasibility 4 → 3 (Flows not in region, Step Functions rework) | **3.95** | 3.60 | 2.85 | A |
| A fit 2 → 3 (baseline shows SOP hunting is a bigger share of hands-on time) | **4.20** | 3.80 | 2.85 | A |
| C fit 4 → 5 (email-trail share well above 30%) | 3.95 | 3.80 | 3.10 | A, C still third |
| C security 2 → 3 (narrow tools + red-team pass) | 3.95 | 3.80 | 3.05 | A, C still third |

**Reading.**
1. **C never leads**, under any weight set or single-cell change. It ranks last on cost, feasibility and
   security, and its fit is no better than B's on today's evidence.
2. **A and B are effectively tied** on the agreed weights (0.15 apart) and on the sponsor's (0.05).
   The leader flips with the weights: B leads when fit or adoption weigh more (sponsor, ops lead), and
   A leads when cost or security weigh more (compliance, finance). **We say so openly rather than
   change the weights.**
3. **What separates them is fit, and the evidence there is not close.** A's lead comes from cost and
   security, on an option that **cannot reach the C1 floor**. The C1 stop rule was agreed before
   building, and it would end an A-only pilot at the second sprint review. B is the only option
   that moves C1, C9 and C10 while staying inside G1–G5.

### Recommendation

**PREFERRED: Option B, a deterministic workflow on Bedrock Flows, with option A's knowledge base as its
SOP layer.** Weighted 3.80 on the agreed weights, effectively tied with A (3.95). B leads under the
sponsor's and ops lead's weights, and it is the only option of the three that can meet the C1 floor.

**BECAUSE**

| Criterion | Reason | Evidence |
|-----------|--------|----------|
| **Fit** | Moves the success criteria the sponsor signs: minutes per break, triage accuracy, draft quality | Pilot slice is 57% routine on a fixed path (M); ROI v1 is 22 → 11.6 min on this design; A tops out near ~17–19 min, short of the C1 floor |
| **Cost** | Lowest run cost of the three, and run cost is small next to the value | ₹2.00 per pilot break, 2.6 model calls, ₹0.48M a year at desk volume (1.7). That is 0.5% of the ₹440 per break baseline, so tokens do not decide this |
| **Feasibility** | Fixed steps can be built and tested one at a time in one quarter, with managed services | Flows + KB + Lambda lookups; the approval gate and batch builder are needed whichever option wins. Step Functions is a like-for-like fallback |
| **Adoption** | The same steps every time, one screen, and analysts approve everything | Ops lead: "analysts must stay in control", "one screen instead of four", "drafts we can trust"; the team was let down by the RPA bot |
| **Security** | The model cannot choose tools or act; injection can at worst distort a draft that a person reviews | Compliance: "A proposal is fine. An action is not." G1–G5 hold by design. Suspicious SSI changes go to a rule that escalates |

**How the choice is de-risked:** B is built on top of A. The first increment is A's knowledge base, which
B's KB node uses. A is also the **rollback** in the agreed stop rule ("roll back to read-only"). Choosing B does
not lose what A offers; if B's drafts fail the C9 or C13 bar, the desk still keeps A.

**RISKS (still open)**

| Risk | How we check | Owner |
|------|--------------|-------|
| Build costs for A and B are guesses; they decide the cost score | Effort estimate per option | Platform / DevOps (Day 5 assignment) |
| Bedrock Flows availability, and prompt caching on Flows prompt nodes, in ap-south-1 | Check in the console; read `cacheReadInputTokens` | Seat holder |
| Classification and extraction accuracy not yet tested | Lab 2 spike: 10 breaks from `data/breaks/breaks.csv` across six types, then 10 more (`spike-log`) | AI Builder |
| Analysts may not trust the drafts | Sprint 2 demo with shift A; C9 rubric on 20 drafts | Ops lead |
| The A-vs-B split of hands-on time is my assumption | Time-in-motion sample, 50 breaks | Ops lead |

**WE WOULD CHOOSE DIFFERENTLY IF**

| Kind | Condition | Then |
|------|-----------|------|
| **A priority changes** | The sponsor adopts compliance's or finance's priorities: security ≥ 40 or cost ≥ 40 (W3 / W4) and accepts that the pilot won't reach the C1 floor | **Choose A**: an assistive pilot that leads 4.20 / 4.05 |
| **A fact changes** | Tagging the 300 tickets shows **> 30% of price/qty breaks need the email trail** (24% today, M), or B's coverage falls below 60% (I5) | **Add a C branch** (Bedrock Agent) for that subset only, behind the same approval gate |
| **A fact changes** | The time-in-motion sample shows SOP hunting is ≥ 40% of hands-on time | A's fit rises to 3 or more: **re-score, and A may be enough** for the pilot |
| **A constraint changes** | Legal or compliance does not accept AI-drafted counterparty messages (assumption 5 in `02-value`) | **Choose A**: B's and C's drafting value disappears |
| **A constraint changes** | Bedrock Flows is not available in the approved region | **Keep B, built on Step Functions**: same steps and costs, a little more code |

**Next:** run the Lab 2 classification spike and commit the spike log. Then ask the sponsor to confirm W0, and the finance
business partner to confirm W4. Platform/DevOps estimates build cost, and I re-score cost. Update ROI v1 input I9
with B's run cost.
