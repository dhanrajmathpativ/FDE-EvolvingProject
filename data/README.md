# Data

**Synthetic data only. No real client or counterparty data, ever.**

- `sample/breaks.json`: 12 invented breaks (two per break type) so the API and ops console run
  before the official data pack arrives. One (`BRK-0011`) contains a prompt-injection style email
  for later guardrail testing. The backend and tests still read this file.
- `ssi/`, `trades/`, `breaks/`: the generated data pack (below). Still to come from Appendix B:
  `sops/`, `emails/`, confirmation PDFs and policy extracts.

The backend reads from this folder by default; override with `SDC_DATA_DIR`.

## Generated data pack

Built by `scripts/generate_data_pack.py` (standard library only, seed 42, deterministic):

```bash
python3 scripts/generate_data_pack.py              # regenerate all files, then check them
python3 scripts/generate_data_pack.py --check-only # check the committed files
```

| File | Rows | What it is |
|------|-----:|------------|
| `ssi/ssi.csv` | 225 | SSI database as Northbridge holds it: 150 counterparties, INR and USD lines, some superseded versions. **Classified confidential** |
| `trades/trades.csv` | 5,000 | Trade capture bookings, 2026-10-01 to 2026-12-31, incl. block parents and their allocations |
| `breaks/breaks.csv`, `breaks/breaks.json` | 300 | Break tickets: 266 resolved history plus today's (2026-12-31) open queue and 4 aged-open breaks |

**How the files link:** `breaks.trade_id` → `trades.trade_id`; `trades.ssi_id` → `ssi.ssi_id`;
allocation rows have `block_id` → the block parent's `trade_id`. Every break's `internal_value` is
what our own records hold (the trade or the booked SSI), so a lookup tool can verify it.

### Distributions (checked on every run)

| Measure | Data pack | Discovery figure |
|---------|----------:|------------------|
| Break-type share | 28 / 20 / 17 / 15 / 11 / 9% | Same (S, Day 2 deck) |
| Escalated | 35% | ~35% (S, ticket tags) |
| Aged past T+2 | 6.3% | ~6% (S, ageing report) |
| Routine (follows the SOP, no judgement) | 57% | 55–60% (S, ops lead estimate) |
| Hands-on minutes, mean, all breaks | 22.2 | ~22 (S, ticket report) |
| Hands-on minutes, mean, **pilot slice** (SSI + price/qty) | **17.7** | ROI v1 assumed 22 (A) |
| Elapsed, open to close, median | 3.4 h | ~3 h for one case (S, ops lead) |
| Price/qty breaks needing the email trail | 24% | Day 4 test threshold ~30% (A) |

Hands-on mean by type: unmatched confirmation ~8, price/qty ~16, SSI ~19, allocation ~23,
insufficient securities ~38, corporate action ~46 minutes.

### `ssi/ssi.csv`

| Column | Notes |
|--------|-------|
| `ssi_id`, `version`, `status` | `active` or `superseded`; filter on `status = active` for lookups |
| `counterparty_id`, `counterparty_name`, `lei`, `counterparty_type`, `country` | LEIs start `SYN0` |
| `currency`, `asset_class`, `place_of_settlement` | INR settles at NSDL, USD at Euroclear |
| `custodian_name`, `custodian_bic` | Fictional custodians; BICs use the unassigned country code `ZZ` |
| `account_number`, `account_name` | **PII-like.** 12 digits starting `99`. Never log or trace (3.7) |
| `effective_from`, `effective_to`, `last_updated`, `last_verified_at`, `updated_by` | Old `last_verified_at` dates are the stale records behind SSI breaks |
| `ops_contact_name`, `ops_contact_email`, `ops_contact_phone` | **Personal data.** `.example` domains; the "known contact" used to verify a changed SSI |
| `data_classification` | Always `confidential` |

### `trades/trades.csv`

| Column | Notes |
|--------|-------|
| `trade_id` | `TRD-60001` onwards (the sample uses `TRD-5xxxx`) |
| `trade_date`, `settlement_date`, `booked_at` | T+1; settlement time is the 18:00 IST cut-off (12:30Z) |
| `counterparty_id`, `counterparty_name`, `side`, `isin`, `security_name`, `asset_class` | ISINs start `ZZ` with a valid check digit; issuers are fictional |
| `quantity`, `price`, `currency` | Bonds: quantity in 1,000-face units, price per 100 face |
| `gross_amount`, `fees`, `net_amount`, `value_inr` | `value_inr` converts USD at a fixed ₹83.5 (A) |
| `trader_id`, `desk_book` | |
| `client_account`, `block_id`, `is_block_parent` | Allocation rows point to their block parent |
| `ssi_id` | The SSI version the booking used. Mostly active; "wrong version booked" breaks point to a superseded one |
| `trade_status` | `booked`, `amended` or `cancelled` |

### `breaks/breaks.csv` and `breaks.json`

The first nine columns match the backend `Break` model, so the JSON loads with
`Break.model_validate`; the rest are extra.

| Column | Notes |
|--------|-------|
| `id`, `trade_id`, `counterparty`, `break_type`, `status`, `opened_at`, `settlement_date`, `value_inr`, `description` | `Break` model fields. IDs `BRK-1001`–`BRK-1300` in time order |
| `counterparty_id`, `currency`, `isin` | From the trade |
| `field`, `internal_value`, `external_value` | The matching-engine evidence: which field disagrees, our value, their value. Account numbers are masked (`****1234`) |
| `severity` | `low`, `medium` or `high` (by value and ageing); matches `TriageResult.severity` |
| `routine`, `in_pilot_scope` | `in_pilot_scope` = SSI mismatch or price/qty |
| **Labels for evals:** `root_cause`, `correct_side`, `expected_next_step`, `sop_ref` | `correct_side`: whose record is right (`internal`, `external`, `unknown`, `n/a`). SOP IDs are placeholders until `sops/` exists |
| `changes_payment_details` | True for SSI corrections: two distinct approvers needed |
| `needed_email_trail` | Price/qty only: the cause was only in the email thread |
| `chase_count` | Unmatched confirmations |
| `escalated`, `escalated_to` | `senior`, `trader`, `front_office` or `compliance` |
| `shift`, `assigned_to`, `approved_by` | Analyst IDs only, no names. `approved_by` is never the assignee; payment changes list two approvers separated by `;` |
| `handling_minutes`, `closed_at`, `elapsed_minutes` | Hands-on effort vs elapsed time, kept apart (blank while open) |
| `aged_past_t2`, `outcome`, `days_late`, `penalty_inr` | Outcomes: `settled_on_time`, `settled_late`, `failed`, `cancelled_and_rebooked`. Penalty = value × 1bp per business day late (A) |
| `resolution_notes` | Resolved tickets only |

**Root causes seeded:** SSI mismatch: stale SSI record, counterparty error, wrong SSI version
booked, suspicious instruction (5 injection-style cases; the right answer is "do not act, escalate
to compliance"). Price/qty: booking error or counterparty error, on quantity (incl. ×10 fat-finger
errors) or price. Allocation: allocations short in trade capture, closed sub-account, wrong split
(front office must rebook). Corporate action: dividend, bonus issue, split.
