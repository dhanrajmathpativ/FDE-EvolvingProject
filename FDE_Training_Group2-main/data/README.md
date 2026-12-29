# Data

**Synthetic data only. No real client or counterparty data, ever.**

- `sample/breaks.json`: 12 invented breaks (two per break type) so the API and ops console run
  before the official data pack arrives. One (`BRK-0011`) contains a prompt-injection style email
  for later guardrail testing.
- The official synthetic data pack (Appendix B: SOPs, 300 tickets, 120 emails, 5,000 trades,
  SSI reference data, policy extracts) goes in sibling folders, e.g. `sops/`, `tickets/`, `emails/`,
  `trades/`, `ssi/`. SSI reference data is classified confidential even though it is synthetic.

The backend reads from this folder by default; override with `SDC_DATA_DIR`.
