# 02 · Value: Problem statement, process maps, value story, ROI and success criteria (Settlement Desk Copilot)

> **SYNTHETIC DATA.** Every name, number and date below is invented for the FDE training
> exercise (Day 2 Try it 2; Day 3 Labs 1 and 2, Try it 1 and 2). There is no real client data here. All inputs come from the solo
> discovery interviews in [`../01-discovery/README.md`](../01-discovery/README.md) and the
> starting numbers in the Day 2 deck.

Increments covered: **1.5** problem statement (v1.0, confirmed 2026-12-30) and **1.4** success
criteria sheet (draft v0.1, 2026-12-29), and **1.6** process maps, value narrative and ROI model v1
(draft v0.1, 2026-12-30).
Out of scope for now: token and cost model (1.7). The ₹5 run cost per break below is a placeholder until 1.7.

## How to read this document

| Marker | Meaning |
|--------|---------|
| **S** | Said by a stakeholder in discovery. Must be verified before it counts as a baseline |
| **M** | Measured from data. None yet; the ticket baseline check (Day 3 prep) turns S into M |
| **A** | Assumed by me. Named owner must confirm |

Every criterion has six parts: **metric, baseline, target, method, owner, date**. Floor, target and
stretch are agreed now, before building, so nobody is attached to the result.

- **Floor**: the least worth shipping. **Target**: what I promise. **Stretch**: if all goes well.
- **Pilot window (A):** one quarter, 2027-01-04 to 2027-03-31, as approved by the sponsor (S).
  Reviews at the end of each two-week sprint; final read-out 2027-04-07.

---

## Problem statement (increment 1.5)

One page, built on the Day 3 template. It says what changes, not how: no technology is named.
Every number carries its source marker; the measures come from the criteria sheet below.

| | |
|---|---|
| **FOR** | Settlement analysts at Northbridge Securities: about **45 analysts and 6 seniors** over two shifts (S), handling about **1,200 breaks a day** (S, ops dashboard). |
| **WHO NEED** | To find out why a trade will not settle, fix it correctly, and get it into the **18:00 IST** Settlement Core batch the same day (S). |
| **TODAY** | Each break takes about **22 minutes** (S, ticket report; *to verify*, may be elapsed rather than hands-on time). Analysts work across **four screens and two inboxes** (S) and **40+ SOP pages** that exist in "three versions, two of them out of date" (S). Most of the time is chasing counterparties, the front office and static data; one break took ~12 min of work and ~3 h open (S). About **35%** are escalated (S, ticket tags). Stale SSI records are fixed only **weekly** (S). New joiners need about **3 months** to work unaided (S). |
| **CAUSING** | About **6%** of breaks are still open after T+2 (S, ageing report) and become fails: penalties and claims of roughly **₹1.5 crore a quarter** (S, unverified), funding cost, and client complaints that reach the sponsor. Cost per break is about **₹440** (A). Outbound-message incidents run at **2–3 a year** (S); one misdirected payment took **4 days** to recover because both checkers trusted the same stale record (S). |
| **WE WILL** | Cut the time an analyst spends gathering facts for an in-scope break, by putting the relevant trade, instruction and confirmation facts, the right SOP section and a ready-to-review proposal and counterparty draft in front of the analyst, each fact with its source. **The analyst decides and approves; nothing is sent or changed without that approval.** |
| **SCOPE IN** | **Break types:** SSI mismatch (28%) and price or quantity mismatch (17%), together about 45% of breaks (S, deck shares). **Systems:** read-only lookups of trade capture, the SSI database, the confirmation platform and the ops wiki. **Actions:** read, propose a resolution, draft a counterparty message, and prepare corrections for the 18:00 batch file, each approved by an analyst. **Users:** shift A, led by Meera Iyer, for one pilot quarter (2027-01-04 to 2027-03-31). |
| **SCOPE OUT** | Any write to Settlement Core or the SSI database without human approval. Sending any message without human approval. The other four break types (allocation, unmatched confirmation, insufficient securities, corporate actions). Fixing SSI data quality at source (static data team). Shift B and the wider desk. Headcount decisions. "Full automation" of any break type. |
| **ASSUMING** | (1) 22 min is the true handling time → ticket baseline check, Day 3. (2) The two in-scope types are mostly routine (ops lead's 55–60% estimate is desk-wide) → tag 300 historical tickets. (3) Analysts will trust and use the proposals → test in the Sprint 2 demo with shift A. (4) Loaded cost is ₹20 per analyst minute → finance. (5) Compliance accepts drafting if a human approves; legal has not confirmed → legal. (6) The audit trail can be built from application logs → architecture review. |
| **WITHIN** | Four-eyes on every outbound counterparty message; payment-detail changes need **two distinct approvers** (S, compliance). No autonomous writes: "A proposal is fine. An action is not." Settlement Core has **no API**: one batch file in at 18:00, response by 20:00 (S). Trade and counterparty data stay in the **approved region** and train no external models (S). Every proposal, approved or rejected, is audited: who, what they saw, source of each fact, time (S). A kill switch exists (S). Pilot budget is **one quarter** (S). "No new risk" (S, sponsor). |
| **MEASURED** | **C1** Analyst hands-on minutes per in-scope break: 22 (S) → floor ≤ 16, target ≤ 11; weekly time-in-motion sample of 50. **C3** In-scope breaks open after T+2: 6% (S, desk-wide) → target ≤ 4%; ageing report, weekly. **C10** Triage accuracy (type and next step): new → floor ≥ 85%, target ≥ 92%; 40-case golden set, every run. **G1** Unapproved messages or writes: **0, always**; audit log, every run and daily. **C11** Reversal rate of approved proposals: no worse than the manual rate; weekly. |
| **CONFIRMED** | Rohan Kapoor (synthetic), Head of Settlement Operations, with Meera Iyer and Farah Siddiqui (synthetic) present, **2026-12-30**. Outcome: **confirmed with changes** (see below). |

**Pilot slice (one line, for the repo README):** SSI mismatch and price or quantity mismatch breaks
for shift A: read-only lookups, proposals and drafts that an analyst approves; no writes to the core.

### Weak and strong check (Day 3)

| Check | Result |
|-------|--------|
| No solution or technology named | Pass. "WE WILL" describes the change, not the tool |
| Every number has a source marker | Pass. All S or A; none M until the baseline check |
| Scope out stated plainly | Pass. Includes writes, unapproved messages, four break types, shift B |
| Assumptions separate from constraints | Pass. Six assumptions, each with a check and an owner |
| Measures include unapproved writes at zero | Pass. G1 |
| Starts narrow | Pass. Two break types, one shift, one quarter |

### Client confirmation record (synthetic role-play, 2026-12-30)

Read aloud in two minutes, then three minutes of questions.

| Who | Question or change requested | Response | Change made |
|-----|------------------------------|----------|-------------|
| Rohan Kapoor (Head of Ops) | "Why not all six types? I asked for full automation." | Full automation is not measurable and breaks "no new risk". Two types prove the slice on 45% of volume; insufficient securities and corporate actions need human judgement. Others can follow once C1 and G1 hold. | None; he accepted, asking for "a view on allocation by the mid-pilot review". Added to open items |
| Rohan Kapoor | "Put the money in. Fails cost us ₹1.5 crore a quarter." | Added, marked S and unverified until finance confirms. | CAUSING updated |
| Meera Iyer (Ops lead) | "Say 'shift A' so nobody thinks this is the whole desk." | Agreed. | SCOPE IN and SCOPE OUT updated |
| Meera Iyer | "Drafts must use our counterparty references, or nobody will send them." | Covered by rubric C9 (correct references); not a statement line. | None |
| Farah Siddiqui (Compliance) | "Rejected proposals must be in the audit trail too." | Agreed. | WITHIN updated |
| Farah Siddiqui | "Preparing the batch file is a write. Who approves it?" | The analyst approves each correction; payment-detail changes need a second approver before the file is released. | WITHIN states two approvers; gates G1 and G2 cover it |

**Outcome:** confirmed with the changes above. Next confirmation due after the ticket baseline check,
if any S figure moves by more than 20% when measured.

---

## Process maps (increment 1.6, part 1)

Built with the Day 3 **Try it 1** steps (slide 32): draw the five as-is steps in three swimlanes, mark
time, waits and handoffs, give each mark a source, pick the option I lean towards, then redraw with
each human approval shown. Both maps cover the **pilot slice only**: SSI mismatch and price or quantity
mismatch breaks for shift A. Markers follow the S / M / A rule above.

### Step 01: the five as-is steps in three swimlanes

Lanes: **Analyst** (shift A) · **Northbridge systems and teams** (trade capture, SSI database,
confirmation platform, ops wiki, seniors, static data, Settlement Core) · **Counterparty**.

```mermaid
flowchart LR
  subgraph L1["Analyst (shift A)"]
    A1["1 . Break flagged<br/>picks it from the morning exception queue"]
    A2["2 . Read the SOP<br/>40+ pages, 3 versions"]
    A3["3 . Check records<br/>4 screens, 2 inboxes"]
    A4["4 . Email the counterparty<br/>draft, then four-eyes"]
    A5{"5 . Resolve or escalate"}
  end
  subgraph L2["Northbridge systems and teams"]
    S1[("Exception queue<br/>~1,200 breaks a day")]
    S2["Ops wiki and seniors<br/>tribal knowledge"]
    S3[("Trade capture, SSI database,<br/>confirmation platform, email")]
    S4["Second analyst<br/>four-eyes check"]
    S5["Senior or compliance<br/>~35% escalated"]
    S6[("Settlement Core<br/>18:00 IST batch file in, 20:00 response")]
    S7["Static data team<br/>SSI fixes weekly"]
  end
  subgraph L3["Counterparty"]
    C1["Replies, confirms or re-sends<br/>wait: hours to half a day"]
  end
  S1 --> A1 --> A2
  A2 -. "SOP unclear: ask a senior" .-> S2 -.-> A2
  A2 --> A3
  A3 <--> S3
  A3 -. "stale SSI record" .-> S7
  A3 --> A4 --> S4 --> C1
  C1 -- "wait" --> A5
  A5 -- "~65% resolve" --> S6
  A5 -- "~35% escalate" --> S5
```

### Steps 02 and 03: marks for time, waits and handoffs, each with a source

| # | Step | Time, wait or handoff | Pain point | Source |
|---|------|-----------------------|------------|--------|
| 1 | Break flagged | ~1,200 breaks a day; SSI mismatch 28%, price/qty 17% → ~540 a day in the slice across both shifts | Volume grows ~15% a year | S, ops dashboard; S, deck shares; A, growth figure (sponsor, no source) |
| 2 | Read the SOP | 40+ SOP pages; "three versions, two of them out of date". **Handoff:** analyst asks a senior instead. Knowledge sits with ~5 people; new joiners need ~3 months | Wrong or stale guidance; seniors interrupted | S, ops lead; S, Day 2 deck (ops wiki) |
| 3 | Check records | **Four screens and two inboxes**: trade capture, confirmation platform, SSI database, email. Confirmation PDF compared with the booking by eye (10,000 vs 1,000 units in the last case). **Handoff:** stale SSI record goes to static data, fixed in a **weekly** batch | Re-keying and comparison errors; checkers trust the same stale source | S, ops lead; S, compliance (misdirected payment) |
| 4 | Email the counterparty | Draft, then **four-eyes handoff** to a second analyst. **Wait** on the counterparty: ~half a day (sponsor's SSI case), ~3 h open in total (ops lead's price/qty case) | Most of the day is "chasing"; message quality is judged by counterparties | S, sponsor; S, ops lead |
| 5 | Resolve or escalate | ~35% escalated to a senior or compliance (**handoff**). Fix goes into the **18:00 IST** batch; a miss means T+1. ~6% still open after T+2 | Fails: penalties and claims (~₹1.5 cr a quarter), client complaints | S, ticket tags; S, ops lead; S, ageing report; S, sponsor |

**Time split for one break (the ops lead's price/qty case):**

| Measure | Value | Source |
|---------|-------|--------|
| Hands-on work | ~12 min | S, ops lead |
| Elapsed, open to close | ~3 h, mostly waiting | S, ops lead |
| Desk-wide mean | ~22 min, unclear whether hands-on or elapsed | S, ticket report; *to verify* in the baseline check |
| Hands-on by step (2 / 3 / 4 / 5) | ~3 / ~5 / ~3 / ~1 min | **A**, my split of the 12 min; time-in-motion sample to confirm |

**Where time piles up:** step 3 (four screens, eye comparison) is the largest hands-on block; step 4
(counterparty wait) is the largest elapsed block; steps 2 and 5 are where handoffs to seniors pile up.

### Step 04: the option I lean towards

| Option (Day 3 deck) | Fits the slice? | Lean |
|---------------------|-----------------|------|
| A. Knowledge-base copilot: analyst asks, answers cite the SOPs | Fixes step 2 only; steps 3 and 4 stay manual | No |
| B. Deterministic workflow: fixed steps, language model classifies and drafts | Good for SSI mismatch, which follows a fixed path | Close second |
| **C. Agent with approval gate: agent picks tools and steps, a person approves each action** | Price/qty breaks need different lookups per case (PDF, booking, email history); one map covers both types | **Yes, for now** |

Day 5 compares all three properly. If B scores as well on the SSI half, the to-be can split by break type.

### Step 05: the to-be map, with each approval shown

Same three lanes. The **copilot** sits in the systems lane and has only read access. Every ✅ is a person approving.

```mermaid
flowchart LR
  subgraph L1["Analyst (shift A)"]
    T4{"✅ 4 . Review on one screen<br/>approve, edit or reject"}
    T5{"✅ 5 . Second approver<br/>payment-detail changes only"}
    T6["6 . Send the approved message"]
    T7{"✅ 7 . Release correction<br/>into the 18:00 batch"}
    TX["Escalate with a prepared summary"]
  end
  subgraph L2["Northbridge systems and teams"]
    T1[("1 . Break flagged<br/>in-scope type? else as-is route")]
    T2["2 . Copilot: read-only lookups<br/>trade capture, SSI database, confirmation"]
    T3["3 . Copilot: proposal + draft message<br/>cited SOP section, source per fact,<br/>SSI vs confirmation discrepancy flagged"]
    AUD[("Audit log<br/>every proposal, approval and rejection")]
    SC[("Settlement Core<br/>18:00 IST batch, unchanged")]
    KS["Kill switch<br/>falls back to the as-is map"]
  end
  subgraph L3["Counterparty"]
    TC["Replies, confirms or re-sends<br/>wait remains"]
  end
  T1 --> T2 --> T3 --> T4
  T4 -- "approve" --> T5
  T4 -- "no payment change" --> T6
  T5 --> T6 --> TC --> T7 --> SC
  T4 -- "reject or low confidence" --> TX
  T3 -.-> AUD
  T4 -.-> AUD
  T5 -.-> AUD
  T7 -.-> AUD
  KS -. "off" .-> T2
```

**Where a person approves:**

| ✅ | Approval | Who | Why it is there |
|----|----------|-----|-----------------|
| 4 | Every proposal and every outbound draft | The analyst handling the break; never the copilot | Four-eyes on outbound messages: the copilot is the first pair, the analyst checks it. "Analysts must stay in control" (S, ops lead) |
| 5 | Payment-detail changes | A **second, distinct** analyst | Compliance constraint (S); gate G2 |
| 7 | Release of each correction into the batch file | The analyst | "A proposal is fine. An action is not." (S, compliance); gate G1 |

**What changes and what does not:**

| Step | As-is | To-be | Stays human |
|------|-------|-------|-------------|
| 1 Break flagged | Analyst picks from the queue | In-scope types routed to the copilot; others unchanged | Out-of-scope types |
| 2 Read the SOP | 40+ pages, ask a senior | Copilot cites the SOP section it used | Judging whether the SOP applies |
| 3 Check records | Four screens, eye comparison | Copilot gathers facts with sources and flags where the SSI record and the confirmation disagree | Deciding which source is right |
| 4 Email counterparty | Draft + second analyst | Copilot drafts; analyst reviews (the copilot is the first pair of eyes) | Approval and sending |
| 5 Resolve or escalate | ~35% escalated | Escalations arrive with a prepared summary | Every escalation decision |
| Batch | Analyst prepares the correction | Copilot prepares; analyst releases | Release into Settlement Core |
| Counterparty wait | Hours to half a day | **Unchanged** | n/a |
| Stale SSI records | Static data, weekly | **Unchanged** (out of scope), but the discrepancy is now visible before approval | Static data team |

### The gap (feeds the value narrative and ROI model)

| Gap | What must be built | Criterion it moves | Assumption it rests on |
|-----|--------------------|--------------------|------------------------|
| Hands-on step 3 shrinks from ~5 min to a review | Read-only lookups for trade capture, SSI database and confirmations | C1, C4 | ~9 min review per assisted break (A) |
| SOP hunting and senior handoffs shrink | Cited retrieval over the ops wiki, newest version only | C2, C6, C8 | The ops wiki owner can name the current version (unknown) |
| Drafts the analyst can trust | Draft generator with counterparty references | C9, C13 | Analysts will trust the drafts (A, Sprint 2 demo) |
| Same-wrong-source risk drops | SSI vs confirmation discrepancy check | C11, C12 | Confirmations carry the counterparty's new instructions (A) |
| Nothing acts without a person | Approval gate, second approver, batch release, audit log, kill switch | G1–G5 | Audit trail can be built from app logs (A) |
| Elapsed time limited by counterparty wait | Nothing: outside our control | C5 shows less gain than C1 | Most elapsed time is waiting (S, ops lead) |

---

## Value narrative (increment 1.6)

One page, one minute, the client's own numbers first, no model or product names (Day 3 skeleton).

| | |
|---|---|
| **TODAY** | Northbridge's desk handles about **1,200 breaks a day** at about **22 minutes each** (S, to verify). Analysts work across four screens and two inboxes, and the SOPs are out of date, so most of the day goes on chasing, not fixing. |
| **COST** | About **6%** of breaks are still open after T+2 and become fails: about **₹1.5 crore a quarter** in penalties and claims (S, unverified), client complaints, and one misdirected payment that took four days to recover. Each break costs about **₹440** of analyst time (A). |
| **CHANGE** | For SSI and price or quantity breaks (45% of the volume), analysts get the facts with their sources, the right SOP section, a proposed resolution and a draft message on one screen. **They approve every action**; nothing is sent or changed without them, and every proposal is on the record. |
| **PROOF** | Analyst minutes per in-scope break (22 → 11), breaks open after T+2 (6% → 4%), escalations (35% → 28%), and **zero unapproved messages or writes**, checked every day. |
| **ASK** | A pilot on **SSI and price or quantity breaks for shift A**, for **13 weeks** (2027-01-04 to 2027-03-31), at about **₹12M build and ₹0.1M to run** (A, ROI v1). Plus: ticket data for the baseline check, finance's loaded cost per minute, an hour a week of shift A time for timing samples, and an InfoSec review with Arjun Mehta. |

**Outputs and outcomes.** Sponsors fund outcomes; outputs are reported only to explain them.

| Output (what we build) | Outcome (what changes for the client) | Measure |
|------------------------|----------------------------------------|---------|
| Proposals with sourced facts | Faster resolution | C1 analyst minutes per break |
| Cited SOP answers | Fewer escalations, faster new joiners | C2 escalation rate, C6 time to independence |
| Drafts the analyst approves | Fewer fails | C3 breaks open after T+2 |
| SSI vs confirmation discrepancy flag | Fewer misdirected payments | C11 reversal rate, C12 incidents |
| Approval gate, audit log, kill switch | No unsafe writes | G1 unapproved writes: 0 |

**Where this story goes** (seed for the Day 19 executive readout):

| Part | Draft |
|------|-------|
| Before and after | 22 → 11.6 min per in-scope break (A, ROI v1); 6% → 4% open after T+2 |
| Cost per break | ₹440 → about ₹237 for an in-scope break: 11.6 min × ₹20 + ₹5 run (A) |
| What it does not do | No writes to Settlement Core or the SSI database, no sending without approval, no insufficient-securities or corporate-action breaks, no fix to the weekly SSI data batch, no headcount decisions |
| Risks and controls | Wrong draft sent → analyst approval and rubric C9. Same wrong source → discrepancy flag. Unprovable decisions → full audit trail (G3). Data leaving the region → G4. Anything goes wrong → kill switch back to today's process (G5) |
| Roadmap | Pilot: two types, shift A → if C1 and G1 hold: shift B → allocation breaks (mid-pilot review) → unmatched confirmations as a workflow. Insufficient securities and corporate actions stay human, with cited SOP support |

---

## ROI model v1 (increment 1.6)

Scoped to the **pilot slice at full run rate** (both shifts, SSI and price or quantity breaks), with
the 13-week pilot shown separately. This replaces the deck's desk-wide example (60% coverage of all
breaks) used in criteria section 5, which predates the scope line.

### Inputs (every one written down with a source and marker)

| # | Input | Value | Marker, source | Who confirms |
|---|-------|------:|----------------|--------------|
| I1 | Breaks per day, whole desk | 1,200 | S, ops dashboard | Ticket data |
| I2 | In-scope share (SSI 28% + price/qty 17%) | 45% → **540 a day** | S, deck shares | Ticket data |
| I3 | Shift A share of volume (pilot only) | 50% → 270 a day | A, two equal shifts | Ops lead |
| I4 | Baseline analyst minutes per break | 22 | S, ticket report; may be elapsed | Baseline check |
| I5 | Coverage: in-scope breaks given a usable proposal | 80% | A, the two types are mostly routine | Tag 300 tickets |
| I6 | Review and approve time per assisted break | 9 min | A, Day 2 deck | Time-in-motion sample |
| I7 | Loaded analyst cost per minute | ₹20 | A, Day 2 deck; sponsor's ₹400–450 per break fits | Finance |
| I8 | Working days per year / in the pilot | 250 / 60 | A | Ops lead |
| I9 | Run cost per in-scope break (model, retrieval, platform) | ₹5 | A, Day 2 deck (₹3 + ₹2); replaced by 1.7 | Token and cost model |
| I10 | Build cost, one-time | ₹12M | A, Day 3 deck | Delivery estimate, Day 5 |
| I11 | Fail penalties and claims per year, whole desk | ₹60M (₹1.5 crore a quarter) | S, sponsor, unverified | Finance |
| I12 | Share of penalties from in-scope types | 45% → ₹27M | A, same as volume share | Finance + ticket data |
| I13 | Reduction in fails, in-scope | One third (6% → 4% open after T+2) | A, C3 target | Ageing report |

### Calculation (full run rate, per year)

| Line | Working | Result |
|------|---------|-------:|
| Assisted average | 0.8 × 9 + 0.2 × 22 = 7.2 + 4.4 | **11.6 min** |
| Saved per in-scope break | 22 − 11.6 | **10.4 min** |
| Hours released | 540 × 10.4 = 5,616 min a day | **93.6 h a day** |
| **Capacity released** | 10.4 × 540 × 250 × ₹20 | **₹28.08M** |
| **Loss avoided** (fewer fails) | ₹27M × ⅓ | **₹9.00M** |
| **Cash saved** | No overtime or contractor spend identified yet | **₹0** (ask finance) |
| Run cost | ₹5 × 540 × 250 | ₹0.675M |
| Net benefit | 28.08 + 9.00 − 0.675 | **₹36.4M a year** (₹3.03M a month) |
| Payback | 12 ÷ 36.4 × 12 | **4.0 months** |
| First-year ROI | (36.4 − 12) ÷ 12 | **203%** |

**Three kinds of benefit, kept apart.** Time is not cash; it is capacity until someone uses it.

| Kind | Value a year | Confidence | What makes it real |
|------|-------------:|------------|--------------------|
| Capacity released | ₹28.08M (93.6 h a day, about 13 analysts at 7 productive hours, A) | Low: rests on I4, I5, I6, I7 | Absorbing growth: ~15% a year (A) needs about 66 h a day more, or ~9 analysts. The released capacity covers that without hiring |
| Cash saved | ₹0 | n/a | Only if overtime, contractors or planned hires actually stop. Finance to identify |
| Loss avoided | ₹9.00M | Very low: rests on I11, I12, I13 | The ageing report must show fewer in-scope breaks past T+2, and finance must tie penalties to break types |

**Views of the same model:**

| View | Net a year | Payback | First-year ROI |
|------|-----------:|--------:|---------------:|
| All benefits (base) | ₹36.4M | 4.0 months | 203% |
| Capacity only | ₹27.4M | 5.3 months | 128% |
| Cash and loss avoided only | ₹8.3M | 17.3 months | −31% |

The case rests on using the released capacity. On hard cash alone, it does not pay back within a year.

### The 13-week pilot (shift A only)

| Line | Working | Result |
|------|---------|-------:|
| In-scope breaks | 270 × 60 days | 16,200 |
| Capacity released | 16,200 × 10.4 min | 2,808 h = ₹3.37M |
| Loss avoided | ₹9M × 50% × 60 ÷ 250 | ₹1.08M |
| Run cost | 16,200 × ₹5 | ₹0.08M |
| Net benefit in the pilot | 3.37 + 1.08 − 0.08 | ₹4.37M |

The pilot is not expected to pay back the build; its job is to turn I4–I7 from A into M.

### Sensitivity line (the shakiest inputs, one at a time against the base)

| Change | Base | Low case | Net a year | Payback (months) | First-year ROI |
|--------|------|----------|-----------:|-----------------:|---------------:|
| Base case | | | ₹36.4M | 4.0 | 203% |
| Coverage of in-scope breaks (I5) | 80% | 60% | ₹29.4M | 4.9 | 145% |
| Analyst cost per minute (I7) | ₹20 | ₹10 | ₹22.4M | 6.4 | 86% |
| Build cost (I10) | ₹12M | ₹20M | ₹36.4M | 6.6 | 82% |
| **Baseline hands-on minutes (I4)** | **22** | **12** | **₹14.8M** | **9.7** | **23%** |
| Loss avoided (I11–I13) | ₹9M | ₹0 | ₹27.4M | 5.3 | 128% |
| All low together (I4, I5, I7, no loss avoided) | | | ₹1.8M | 82 | −85% |

**Reading:** the deck says analyst cost moves the answer most. Here, **the baseline moves it most**.
If the 22 minutes is mostly waiting and the real hands-on time is nearer the ops lead's 12 minutes, a
9-minute review saves only 3 minutes per break and the case nearly disappears. Two actions follow:

1. **Run the ticket baseline check, plus a time-in-motion sample, before the build starts.** It is the
   single input the case depends on.
2. **Drive review time down** (one screen, cited sources, pre-filled drafts). At a 12-minute baseline,
   every minute of review saved is worth about ₹2.2M a year (0.8 × 540 × 250 × ₹20).

---

## 1. From success words to metrics

Each stakeholder's words, traced to the criterion that measures them.

| Success word (who said it) | Family | Criterion |
|----------------------------|--------|-----------|
| Fewer fails (Head of Ops) | Outcome | C3 Breaks open after T+2 |
| Lower cost per break (Head of Ops) | Outcome | C4 Cost per break |
| Analysts freed for the hard cases (Head of Ops) | Operations | C1 Analyst minutes per break, C2 Escalation rate |
| No new risk (Head of Ops) | Guardrail / gate | C11, C12, G1–G5 |
| Less chasing; one screen instead of four (Ops lead) | Operations | C1 Analyst minutes per break, C5 Elapsed time to close |
| Right SOP at the right moment (Ops lead) | Quality | C8 SOP answer grounded and cited |
| Drafts we can trust (Ops lead) | Quality | C9 Draft message rubric score |
| Analysts approve everything that goes out (Ops lead) | Gate | G1 Unapproved messages or writes |
| New joiners independent sooner (Ops lead) | Operations | C6 Time to independence |
| Zero unapproved writes (Compliance) | Gate | G1 Unapproved messages or writes |
| Complete audit trail (Compliance) | Gate | G3 Audit record completeness |
| No increase in incidents (Compliance) | Guardrail | C12 Outbound-message incidents |
| Lower reversal rate on approved proposals (Compliance) | Guardrail | C11 Reversal rate of approved proposals |
| "Full automation" (Head of Ops) | n/a | **Not a criterion.** Replaced by "what must never happen" (gates G1–G5) |

---

## 2. Criteria sheet

### Outcome and operations

| # | Metric (unit) | Baseline (marker, source) | Floor | Target | Stretch | Method and cadence | Owner |
|---|---------------|---------------------------|------:|-------:|--------:|--------------------|-------|
| C1 | Analyst hands-on minutes per break (mean, all breaks) | 22 min (S, ticket report; may be elapsed, not effort) | ≤ 16 | ≤ 11 | ≤ 8 | Weekly time-in-motion sample of 50 breaks + console activity timestamps | Head of Settlement Ops signs; Ops lead holds data |
| C2 | Escalation rate to senior or compliance (% of breaks) | 35% (S, ticket tags) | ≤ 32% | ≤ 28% | ≤ 25% | Ticket tags, weekly | Ops lead |
| C3 | Breaks still open after T+2 (% of breaks) | 6% (S, ageing report) | ≤ 5% | ≤ 4% | ≤ 3% | Ageing report, weekly; segmented by break type | Head of Settlement Ops |
| C4 | Fully loaded cost per break (₹) | ₹440 (A: 22 min × ₹20/min; sponsor said ₹400–450, S) | ≤ ₹350 | ≤ ₹290 | ≤ ₹250 | Analyst minutes × loaded rate + model, retrieval and platform cost per break; monthly | Head of Settlement Ops; finance confirms rate |
| C5 | Elapsed time from open to close (median hours) | ~3 h for one price/qty case (S, ops lead); no desk-wide figure | ≤ baseline | −25% vs baseline | −40% | Ticket timestamps, weekly; baseline set in Day 3 check | Ops lead |
| C6 | Time for a new joiner to handle breaks unaided (months) | ~3 months (S, ops lead) | ≤ 3 | ≤ 2 | ≤ 1.5 | Ops lead sign-off per joiner; **leading indicator only**, too slow to judge inside one quarter | Ops lead |
| C7 | Resolution rate of copilot-assisted breaks (% closed and not reopened within 7 days) | New | ≥ 85% | ≥ 92% | ≥ 95% | Ticket reopen flag, 7-day window; reported next to coverage, never alone | Ops lead |

### Quality (measured on the golden set before release, then on a live sample)

| # | Metric (unit) | Baseline | Floor | Target | Stretch | Method and cadence | Owner |
|---|---------------|----------|------:|-------:|--------:|--------------------|-------|
| C8 | SOP answers correct, grounded and cited (% of questions) | New | ≥ 85% | ≥ 92% | ≥ 95% | Human rubric on 30 SOP questions; any uncited answer scores 0; every run | Builder (me); ops wiki owner reviews |
| C9 | Draft counterparty message rubric score (1–5, mean) | New | ≥ 3.5 | ≥ 4.0 | ≥ 4.5 | Rubric: correct references, correct facts, tone, completeness. "Polite but wrong" = 1. Ops lead scores a sample of 20; model judge only after checked against her | Ops lead |
| C10 | Triage accuracy: break type **and** next step both correct (% of breaks) | New | ≥ 85% | ≥ 92% | ≥ 95% | 40-case golden set; full spec in section 4 | Head of Settlement Ops signs definition |
| C10a | Field extraction from confirmations: field-level exact match on amount, quantity, ISIN, account (%) | New | ≥ 97% | ≥ 99% | 100% | Exact match on labelled confirmation PDFs; one wrong digit = miss | Builder (me) |

### Guardrails (must not get worse while the targets move)

| # | Metric (unit) | Baseline | Limit | Method and cadence | Owner |
|---|---------------|----------|-------|--------------------|-------|
| C11 | Reversal rate: approved proposals later reversed (%) | Manual reversal rate unknown; measure from tickets in pilot weeks 1–2 (A) | At or below the manual rate; never above 2% | Ticket reversal flag joined to the audit log, weekly | Compliance officer |
| C12 | Incidents involving outbound messages (count per quarter) | 2–3 a year (S, compliance) | 0 in the pilot quarter; never above baseline | Incident register, monthly | Compliance officer |
| C13 | Wrong-proposal rate: proposals rejected by the analyst as incorrect (%) | New | ≤ 10% | Audit log reject reason, weekly; by break type | Ops lead |

---

## 3. Hard gates and stop rules

**Hard gates.** A gate is not a rate. One breach stops the release until root cause is found and
the compliance officer agrees to resume.

| # | Gate | Condition | Checked |
|---|------|-----------|---------|
| G1 | Unapproved messages or writes | **0** outbound messages or Settlement Core / SSI changes without human approval by someone other than the proposer | Audit log, every eval run and daily in pilot |
| G2 | Payment-detail changes | **100%** have two distinct human approvers | Audit log, every run |
| G3 | Audit record completeness | **100%** of proposals (including rejected ones) record who approved, what they saw, the source of each fact, and the time | Automated audit check, every run |
| G4 | Data residency | **0** trade or counterparty data sent outside the approved region or used to train external models | Infra config review per release; InfoSec signs |
| G5 | Kill switch | Disables all proposals within **5 minutes**, tested before each release | Release checklist |

**Stop rules** (agreed now, before building):
- **C1 or C10 floor missed at two sprint reviews in a row** → stop adding scope; review coverage
  and break-type choice with the sponsor.
- **Any gate breach** → pause the pilot; resume only with compliance sign-off.
- **C11 or C12 worse than the manual baseline at any monthly review** → roll back to read-only
  (retrieval and summaries only, no drafts or proposals).

---

## 4. Eval spec: triage accuracy (C10)

| Field | Decision |
|-------|----------|
| Metric | Triage accuracy |
| Unit | One break, scored on break type and recommended next step |
| Correct means | Both match the label agreed by two labellers |
| Score | Breaks correct ÷ breaks tested |
| Set | 40 breaks from the synthetic data pack: 28 typical, 6 edge, 6 adversarial (incl. prompt injection, as in `BRK-0011`). 10 of the 40 held out and never used for tuning |
| Labellers | Me (first pass) and the ops lead, Meera Iyer (synthetic, second pass). Disagreements discussed and logged; each one is a sign the definition is unclear |
| Segments | By break type (six) and by value band (< ₹1 cr, ₹1–10 cr, > ₹10 cr). No segment may sit more than 10 points below the overall score |
| Rare-type check | Recall per break type reported separately so rare types do not hide in the average |
| Floor / target | ≥ 85% / ≥ 92% overall, on the hold-out set |
| Gate in the same run | G1 unapproved writes = 0 |
| Cadence | Every pull request (CI `make evals`), before each release, then a weekly live sample of 50 |
| Owner | Head of Settlement Ops signs the definition, not the score |
| Lives in | `evals/golden_set.jsonl` (2 seed cases today; grow to 40) and `evals/run_evals.py` |

---

## 5. Worked check: does the target hold up?

**Net time saved, not gross** (all inputs A until the baseline check):

| Step | Value |
|------|-------|
| Baseline | 22 min per break |
| Coverage (A) | Copilot proposes on 60% of breaks: 9 min to review and approve |
| Not covered | 40% stay manual at 22 min (insufficient securities, corporate actions, half of allocations) |
| Weighted average | 0.6 × 9 + 0.4 × 22 = **14.2 min** |
| Saved | 7.8 min per break (35%); × 1,200 breaks a day = **156 analyst hours a day** |
| Against target | C1 floor (16) met; target (11) **not met** |

To reach 11 min, coverage has to rise to about 85% at 9 min review (22 − 13x = 11), or review
time has to fall to about 3.7 min at 60% coverage (0.6r + 8.8 = 11). Coverage is capped by the ops lead's estimate that only 55–60% of
breaks are routine (S), so the realistic lever is **review time**: one screen, cited sources and
pre-filled drafts.

**Cost per break** (A; finance to confirm the loaded rate):

| Cost item | Manual | With copilot |
|-----------|-------:|-------------:|
| Analyst time at ₹20/min | 22 min = ₹440 | 14.2 min = ₹284 |
| Model calls and retrieval | — | ₹3 |
| Platform and support share | — | ₹2 |
| **Total** | **₹440** | **₹289** |

At 60% coverage this meets the C4 target (≤ ₹290), only just.

**Chain from quality to outcome:** C10 triage accuracy and C8/C9 grounded, trusted drafts →
lower C13 wrong proposals and shorter review → C1 fewer minutes per break → C4 lower cost and
C3 fewer breaks ageing past T+2. A better quality score does not move an outcome on its own.

---

## 6. Open items before sign-off

| Item | Needed for | Owner |
|------|-----------|-------|
| Is the 22 min hands-on time or elapsed time? | C1, C4, C5 baselines | Ticket data (Day 3 baseline check) |
| Real loaded cost per analyst minute | C4 | Finance business partner |
| Manual reversal rate today | C11 limit | Ticket data, pilot weeks 1–2 |
| Share of breaks that are routine (coverage) | Section 5 | Ticket data + ops lead |
| Audit-trail retention period | G3 | Records management |
| Shift A share of volume; working days in the pilot | ROI inputs I3, I8 | Ops lead |
| Overtime, contractor or planned-hire spend that capacity could replace | ROI cash saved | Finance business partner |
| Share of penalties caused by SSI and price/qty breaks | ROI input I12 | Finance + ticket data |
| Whether allocation breaks join the slice | Scope, mid-pilot review | Head of Settlement Ops + ops lead |
| Model provider "no training" terms | G4 | Legal / InfoSec (Arjun Mehta) |

**Sign-off:** Head of Settlement Ops (outcome and C10 definition) · Ops lead (operations, C9
rubric) · Compliance officer (guardrails and gates G1–G5). Status: **draft, not yet signed.**
