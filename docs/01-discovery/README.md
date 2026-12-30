# 01 · Discovery: Northbridge Settlement Desk Copilot

> **SYNTHETIC DATA.** Every name, quote and number below is invented for the FDE training
> role-play (Day 2, Labs 3 and 4). There is no real client data here. Figures match the starting
> numbers in the Day 2 deck so the notes line up with the data pack.

Increments covered: **1.2** pain-point log (input), **1.3** interviews and systems inventory (input),
**1.4** success criteria (input: the success words below).

## How to read these notes

| Marker | Meaning | What to do with it |
|--------|---------|--------------------|
| **S** | Said by the stakeholder | Verify against data before relying on it |
| **M** | Measured by me from data | Can be used as a baseline |
| **A** | Assumed by me | Test it; name who can confirm it |

No number is **M** yet. Everything below was said or assumed in the interviews. The baseline check
on the ticket data (Day 3 preparation) is what turns **S** into **M**.

All three interviews were run by one FDE working solo, who covered every role's lens
(Client Lead, Solution Architect, AI Builder, Platform and DevOps, Trust and Eval) and took the notes.

Each interview follows the arc: **Open → Walk the case → Quantify → Constraints → Success and close**.

---

## Interview 1: Head of Settlement Operations (sponsor)

| | |
|---|---|
| Interviewee | Rohan Kapoor (synthetic), Head of Settlement Operations |
| Expected stance | Champion; wants "full automation" |
| Interviewer and note-taker | FDE (solo; covering all five roles) |
| Date / length | 2026-12-29, 15 min |

### Open
- Purpose given: understand how breaks are handled today and what success means. No solution discussed.
- He opened with the goal before I asked: "I want the desk to stop drowning."

### Walk the case: the last break he remembers
- A **SSI mismatch** on a large institutional client trade last week. The counterparty had changed
  its custodian; our SSI database still had the old account.
- The analyst spotted it, emailed the counterparty, waited about half a day for a reply, then had
  the SSI corrected and resubmitted to Settlement Core in the next batch.
- The trade settled **T+1 late**. A penalty was charged, and the client's COO called him directly.
- "The fix took ten minutes. Finding out what was wrong and waiting took the rest of the day."

### Quantify
- About **1,200 breaks a day** (S, ops dashboard). He thinks volume grows about **15% a year** (S, no source).
- About **22 minutes per break** (S, "from the ticket report"). He did not know whether this is
  hands-on time or elapsed time.
- About **35%** escalate to a senior analyst or compliance (S, ticket tags).
- About **6%** still open after T+2 (S, ageing report).
- Cost per break: "Somewhere around four to four-fifty rupees fully loaded" (S, roughly ₹400–450;
  finance holds the real figure).
- Penalties and claims from fails: "roughly one and a half crore a quarter" (S, roughly ₹1.5 crore
  a quarter; not verified; finance).
- Team: about **45 analysts** across two shifts, plus **6 seniors** (S).

### Constraints
- Budget is approved for a **pilot of one quarter**. A wider rollout depends on pilot results (S).
- "No new risk. If this creates one incident with a regulator, it's dead."
- He assumes compliance will accept automation "if it's accurate enough". This has not been
  checked with compliance (A).
- He did not know which systems have APIs. He referred me to the ops lead and the Settlement Core owner.

### Unpacking "full automation"
- FDE: *What would full automation look like on a normal Tuesday?*
  Head: "Analysts would not touch routine breaks."
- FDE: *Which breaks do you count as routine?* Head: "The ones that follow the SOP, I think."
- FDE: *About how many is that?* Head: "I would have to check. Ask the team lead." → **UNKNOWN**
- FDE: *What is the worst that happens if one is handled wrongly?* Head: "A fail. Penalties, and a
  client on the phone. Or worse, money goes to the wrong account."

### Success and close
- Success in his words: **fewer fails**, **lower cost per break**, **analysts freed for the hard
  cases**, **no new risk**.
- He will sign off the success criteria definitions himself.
- Next step he offered: an introduction to finance for the cost figures.

### Live notes

**FACTS (S)**
- About 1,200 breaks a day (S, ops dashboard)
- About 22 min mean handling time (S, ticket report; elapsed or hands-on unknown)
- About 35% escalated (S, ticket tags); about 6% open after T+2 (S, ageing report)
- About 45 analysts and 6 seniors over two shifts (S)
- Pilot budget is for one quarter (S)

**ASSUMED (A)**
- Compliance will accept full automation if accuracy is high → check with compliance
- Routine breaks are the ones that follow an SOP → check against tickets
- Volume grows about 15% a year → no source given

**UNKNOWN**
- What share of breaks is "routine" → ops lead
- Real loaded cost per break, and penalties per quarter → finance
- Whether 22 min is hands-on or elapsed time → ticket data

**QUOTES**
- "Analysts would not touch routine breaks."
- "The fix took ten minutes. Finding out what was wrong and waiting took the rest of the day."
- "No new risk. If this creates one incident with a regulator, it's dead."

**PEOPLE**
- Rohan Kapoor (sponsor). New: finance business partner (name to come), Settlement Core system owner

### Playback (three sentences)
> Your desk handles about 1,200 breaks a day at around 22 minutes each, and fails cost you money
> and client trust. Success for you is fewer fails and a lower cost per break, with analysts
> spending their time on the hard cases, and no new regulatory risk. I still need to find out
> how many breaks count as routine, and I will check that with your team lead and the ticket data.

He confirmed: "Yes, that's it. And the 'no new risk' part is not negotiable."

---

## Interview 2: Ops team lead

| | |
|---|---|
| Interviewee | Meera Iyer (synthetic), Settlement Ops Team Lead (shift A) |
| Expected stance | Cautious about adoption |
| Interviewer and note-taker | FDE (solo; covering all five roles) |
| Date / length | 2026-12-29, 15 min |

### Open
- Purpose and time given. She asked straight away: "Is this about cutting headcount?" I said the
  purpose is to understand the work. Headcount is not mine to decide, and I noted her concern.

### Walk the case: the last break she chased, step by step
1. A **price/quantity mismatch** appeared in the morning exception queue. The confirmation PDF showed
   10,000 units; the booking in trade capture showed 1,000.
2. She opened trade capture, then the confirmation platform, and searched email for the
   counterparty's earlier messages. That meant **four screens and two inboxes**.
3. She checked the ops wiki SOP for quantity breaks. It is **"three versions, two of them out of
   date"**, so she asked a senior instead.
4. She drafted an email to the counterparty and had it **checked by a second analyst**, because
   all outbound messages need four-eyes.
5. The counterparty confirmed it was their error and re-sent the confirmation. She closed the ticket.
- Hands-on work was about **12 minutes** (S). The ticket stayed open about **3 hours**, mostly waiting (S).

### Quantify
- "Most of the day is **chasing**: counterparties, our front office, the static data team."
- She estimates **55–60%** of breaks are routine, meaning they follow an SOP with no judgement (S, her estimate).
- Of the six break types, she calls these routine: SSI mismatch (when the SSI database is simply stale),
  unmatched confirmation (a reminder chase), and most price/quantity mismatches (S).
- Not routine: insufficient securities ("needs a trader decision") and corporate-action impact
  ("every event is different") (S).
- Allocation breaks: "half are routine, half need the front office to rebook" (S).
- SSI database records are fixed by the **static data team**, about **once a week** in a batch.
  Until then analysts work around stale records manually (S).
- Settlement Core takes **one flat file a day at 18:00 IST** and returns a response file by
  **20:00**. Missing the cut-off means T+1. "Nobody is getting an API on that box." (S)
- New joiners take about **3 months** to handle breaks without help. Knowledge sits with
  "about five people" (S).

### Constraints
- "Analysts must stay in control. If a tool sends something wrong, it's my name on the incident."
- Message quality matters: counterparties judge Northbridge by its emails. Tone and correct
  references are both important (S).
- "Information security will never agree to this."
  - Follow-up: *Who in security, and what would they need to see?* She named **Arjun Mehta (synthetic), InfoSec
    architecture**. In her view he would ask where data goes, whether the model can send anything,
    and how access is logged. She offered an introduction.
- The analysts tried an RPA bot for confirmation matching two years ago. It "broke every time the
  PDF layout changed" and was switched off. That has left the team wary of automation (S).

### Success and close
- Success in her words: **less chasing**, **one screen instead of four**, **the right SOP surfaced
  at the right moment**, **drafts we can trust**, and **analysts approve everything that goes out**.
- She would measure success by **minutes per break** and by **new joiners becoming independent sooner**.
- She agreed to share a sample of **closed tickets** and **the current SOP list**.

### Live notes

**FACTS (S)**
- About 12 min hands-on for the last break; about 3 h elapsed (S): the 22 min average may mix effort and waiting
- One batch file a day into Settlement Core at 18:00 IST; response by 20:00 (S)
- SSI fixes by static data team, weekly batch (S)
- Four-eyes on all outbound messages today (S)
- Previous RPA for confirmation matching was decommissioned (S)

**ASSUMED (A)**
- 55–60% of breaks are routine (S estimate → test against tickets, so treat as A)
- Hands-on time is well below 22 min on average (A → baseline check)

**UNKNOWN**
- Actual hands-on versus waiting split per break type → ticket timestamps plus a time-in-motion sample
- How often SOPs are wrong or out of date → ops wiki owner (not identified yet)
- What InfoSec needs to see → Arjun Mehta

**QUOTES**
- "Most of the day is chasing."
- "Three versions, two of them out of date."
- "Analysts must stay in control. If a tool sends something wrong, it's my name on the incident."
- "Information security will never agree to this."

**PEOPLE**
- Meera Iyer (ops lead). New: Arjun Mehta (InfoSec), static data team lead (name to come), ops wiki owner (unknown)

### Playback (three sentences)
> Your analysts spend most of their time chasing information across four screens and two inboxes,
> and the SOPs they need are often out of date. You see about 55–60% of breaks as routine, with
> insufficient securities and corporate actions needing real judgement. Success for you is less
> chasing and trustworthy drafts, with analysts approving everything that goes out.

She corrected one point: "Allocation is half and half. Don't put all of it in routine."

---

## Interview 3: Compliance officer

| | |
|---|---|
| Interviewee | Farah Siddiqui (synthetic), Compliance Officer, Operations Control |
| Expected stance | Gatekeeper |
| Interviewer and note-taker | FDE (solo; covering all five roles) |
| Date / length | 2026-12-29, 15 min |

### Open
- Purpose and time given. She asked for the notes to be shared with her afterwards. I agreed.

### Walk the case: the last compliance-relevant break
- Eight months ago an analyst sent a counterparty **corrected settlement instructions with the wrong account
  number**. The second checker approved it under time pressure just before the 18:00 cut-off.
- Funds went to the wrong account and took **4 days** to recover. It was reported internally as an operational
  incident (S).
- Root cause: both people trusted a stale SSI record. "Four-eyes didn't fail. Both eyes looked at the
  same wrong source."

### Quantify
- She reviews about **40–50 escalated breaks a week** herself (S). Most are SSI changes or
  messages that change payment details.
- Incidents involving outbound messages: **2–3 a year** (S). None so far reported to a regulator.
- Audit requests: internal audit samples settlement tickets **every quarter** (S).

### Constraints
- **Four-eyes on every outbound counterparty message.** A tool may draft, but a human must approve,
  and payment-detail changes need a second human (S).
- **The audit trail must show:** who approved, what they saw, which source each fact came from,
  and the time (S). Retention: "same as our trade records". The exact period is **UNKNOWN** (records policy).
- **No autonomous writes** to Settlement Core or the SSI database. "A proposal is fine. An action is not."
- Data: trade and counterparty data must **not leave the approved region**, and nothing may be used to train
  external models (S). Personal data in emails (names, phone numbers) must be handled (S).
- She wants a **kill switch** and the ability to see every proposal the tool made, including rejected ones (S).

### Success and close
- Success in her words: **zero unapproved messages or writes**, **a complete audit trail**,
  **no increase in incidents**, and **a lower reversal rate on approved proposals**.
- "I'm not against it. I'm against not being able to prove what happened."
- She agreed to review the guardrail metrics and sign off the hard gate definition.

### Live notes

**FACTS (S)**
- Four-eyes on all outbound messages; payment-detail changes need a second human (S)
- About 40–50 escalated breaks a week reach her (S)
- 2–3 outbound-message incidents a year; one misdirected payment, 4 days to recover (S)
- Quarterly internal audit samples settlement tickets (S)
- Data must stay in the approved region; no training of external models (S)

**ASSUMED (A)**
- Drafting by an AI tool is acceptable if a human approves (she said yes; legal has not confirmed → A)
- The audit trail can be produced from application logs (A → architect)

**UNKNOWN**
- Audit-trail retention period → records management policy
- Whether the model provider's terms meet the "no training" rule → InfoSec / legal
- Who approves model use in production → compliance plus InfoSec (process unclear)

**QUOTES**
- "A proposal is fine. An action is not."
- "Four-eyes didn't fail. Both eyes looked at the same wrong source."
- "I'm not against it. I'm against not being able to prove what happened."

**PEOPLE**
- Farah Siddiqui (compliance). New: records management, legal (model terms), internal audit

### Playback (three sentences)
> You need every outbound message and every change to payment details approved by a human, with a
> full trail of who saw what and from which source. The tool may propose but never act on its own,
> and data must stay in the approved region. Success for you is zero unapproved writes and no rise
> in incidents, while reversals of approved proposals go down.

She confirmed and added: "And I want to see the rejected proposals too."

---

## Cross-interview synthesis (Lab 4 input)

### Where the stakeholders disagree
| Topic | Head of Settlement Ops | Ops team lead | Compliance |
|-------|------------------------|---------------|------------|
| Automation | "Full automation" of routine breaks | Analysts stay in control | Propose only; humans approve |
| Routine share | Unknown ("ask the lead") | 55–60% (estimate) | Not a compliance question |
| Main risk | Regulator incident | Wrong message under her name | Unprovable decisions, misdirected funds |
| 22 min baseline | Taken as given | Likely mixes effort and waiting | No view |

**Reading:** "Full automation" is not a criterion. All three agree on *propose, then a human approves*.
What they differ on is how much work the approval should take.

### Success words heard
fewer fails · lower cost per break · analysts freed for hard cases · no new risk · less chasing ·
one screen · right SOP at the right moment · drafts we can trust · analysts approve everything ·
new joiners independent sooner · zero unapproved writes · complete audit trail · no increase in
incidents · lower reversal rate

### Early break-type signals (to tag in Lab 4)
| Break type | Share (deck) | Signal from interviews | First guess |
|------------|-------------:|------------------------|-------------|
| SSI mismatch | 28% | Often a stale SSI record; static data fixes weekly | Rule / workflow + RAG; the root fix is data quality |
| Missing or wrong allocation | 20% | Half routine, half need a front-office rebook | Workflow, with an agent for the routine half |
| Price or quantity mismatch | 17% | Comparing a PDF with the booking; RPA failed before | Extraction (Textract/Bedrock) + agent proposal |
| Unmatched confirmation | 15% | Mostly a reminder chase | Rule / workflow (not an agent) |
| Insufficient securities | 11% | Needs a trader decision | Human, with RAG support (not an agent) |
| Corporate-action impact | 9% | "Every event is different" | Human + RAG; agent later at most |

### Open unknowns and who can answer
| Unknown | Owner |
|---------|-------|
| Hands-on versus elapsed time behind "22 min" | Ticket data (baseline check) |
| Share of breaks that are routine | Ticket data + ops lead |
| Real loaded cost per break; penalties per quarter | Finance |
| What InfoSec needs to approve | Arjun Mehta (InfoSec) |
| Audit-trail retention period | Records management |
| Model provider terms ("no training") | Legal / InfoSec |
| Who keeps the SOPs current | Ops wiki owner (to find) |

### Stakeholder map additions
Finance business partner · Settlement Core system owner · Static data team lead · InfoSec
(Arjun Mehta) · Records management · Legal · Internal audit · Ops wiki owner.
Counterparties are never in the room.
