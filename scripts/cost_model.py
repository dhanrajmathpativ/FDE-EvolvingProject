"""Token cost model for options A, B and C (increment 1.7). Standard library only.

Prints the tables used in docs/03-options/README.md, section "Cost model".

    python3 scripts/cost_model.py            # base case + sensitivity
    python3 scripts/cost_model.py --json     # raw numbers

Tokens only: no vector store, Flows node transitions, Guardrails, Lambda or logging.
Every constant below is an assumption (A) or a measurement from the data pack (M); edit and rerun.
"""

from __future__ import annotations

import argparse
import copy
import csv
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"

# ---------------------------------------------------------------- volume and FX
BREAKS_PER_DAY = 1200          # S, ops dashboard / Day 2 deck
DAYS_PER_MONTH = 22            # A, Day 4 deck
PILOT_SHARE = 0.45             # S, SSI 28% + price/qty 17%
USD_INR = 83.5                 # A, same fixed rate as the data pack
CHARS_PER_TOKEN_JSON = 3.5     # A, JSON and IDs tokenise denser than prose (~4)

MIX = {                        # S, Day 2 deck; data pack matches (M)
    "ssi_mismatch": 0.28, "allocation": 0.20, "price_quantity": 0.17,
    "unmatched_confirmation": 0.15, "insufficient_securities": 0.11, "corporate_action": 0.09,
}

# ---------------------------------------------------------------- prices, USD per 1M tokens
# A: Bedrock on-demand list prices; verify in the Pricing Calculator for the approved region
# (ap-south-1 via APAC cross-region inference). Cache write = 1.25x input, read = 0.1x input.
# Reasoning (extended thinking) tokens are billed as output tokens.
MODELS = {
    "small": {"name": "Claude Haiku 4.5", "in": 1.00, "out": 5.00, "cw": 1.25, "cr": 0.10, "min_cache": 4096},
    "large": {"name": "Claude Sonnet 4.5", "in": 3.00, "out": 15.00, "cw": 3.75, "cr": 0.30, "min_cache": 1024},
    "embed": {"name": "Titan Text Embeddings V2", "in": 0.02, "out": 0.0, "cw": 0.0, "cr": 0.0, "min_cache": 10**9},
}
CACHE_HIT = 0.90  # A: ~1.25 breaks/min over two shifts keeps a 5-min TTL warm; misses at gaps


def measured_tokens() -> dict:
    """Token sizes of what each step sends, measured on the data pack (M)."""
    rows = list(csv.DictReader(open(DATA / "breaks" / "breaks.csv")))
    core = ["id", "trade_id", "counterparty", "break_type", "status", "opened_at", "settlement_date",
            "value_inr", "description", "currency", "isin", "field", "internal_value",
            "external_value", "severity"]  # never the eval labels
    brk = sum(len(json.dumps({k: r[k] for k in core})) for r in rows) / len(rows)
    trades = list(csv.DictReader(open(DATA / "trades" / "trades.csv")))
    trd = sum(len(json.dumps(t)) for t in trades) / len(trades)
    ssi = list(csv.DictReader(open(DATA / "ssi" / "ssi.csv")))
    ssi_c = sum(len(json.dumps(s)) for s in ssi) / len(ssi)
    pq = [r for r in rows if r["break_type"] == "price_quantity"]
    email = sum(r["needed_email_trail"].lower() == "true" for r in pq) / len(pq)
    mix = {t: sum(r["break_type"] == t for r in rows) / len(rows) for t in MIX}
    rnd = lambda c: int(round(c / CHARS_PER_TOKEN_JSON, -1))
    return {"break": rnd(brk), "trade": rnd(trd), "ssi": rnd(ssi_c), "email_trail_share_pq": email, "mix": mix}


M = measured_tokens()
BRK, TRD, SSI = M["break"], M["trade"], M["ssi"]
EMAIL_PQ = M["email_trail_share_pq"]       # M, 24% of price/qty breaks
KB_CHUNK, KB_TOPK = 300, 5                 # A, Bedrock KB default fixed chunking and numberOfResults
SOP = KB_CHUNK * KB_TOPK                   # 1,500 tokens of retrieved SOP per retrieval
QUERY = 40                                 # A, embedded query


def step(name, model, share, fresh, out, prefix=0, reasoning=0, calls=1.0):
    """One model step. share = fraction of breaks of a type that run it; calls = per break."""
    return dict(name=name, model=model, share=share, fresh=fresh, prefix=prefix, out=out,
                reasoning=reasoning, calls=calls)


# ---------------------------------------------------------------- option A: Bedrock Knowledge Bases
# Analyst asks questions; RetrieveAndGenerate answers with citations. No actions, no drafts.
# RetrieveAndGenerate does not expose cache points, and the only stable text (~600-token template)
# is below the 1,024 minimum anyway, so A runs uncached.
A_Q_SHARE, A_Q_PER_BREAK = 0.80, 3         # A, Day 4 deck demo
A_TEMPLATE, A_QTEXT, A_ANSWER = 600, 60, 350
A_HISTORY = (0 + 1 * (A_QTEXT + A_ANSWER) + 2 * (A_QTEXT + A_ANSWER)) / 3  # avg over Q1..Q3


def option_a(_type: str) -> list:
    q = A_Q_SHARE * A_Q_PER_BREAK
    return [
        step("Embed query (KB retrieve)", "embed", 1, QUERY, 0, calls=q),
        step("Rephrase follow-up (KB session)", "large", 1, 300 + A_HISTORY * 1.5, 60, calls=q * 2 / 3),
        step("Generate cited answer", "large", 1, A_TEMPLATE + BRK + SOP + A_QTEXT + A_HISTORY, A_ANSWER, calls=q),
    ]


# ---------------------------------------------------------------- option B: Bedrock Flows
# Fixed path; rules (Lambda nodes) compare fields, the model classifies, extracts and drafts.
# Unmatched confirmations leave the flow after classify (rule-based reminder, no model).
# Reasoning off by design: the decision is a rule, the model only explains and drafts.
B_PROPOSE_PREFIX, B_DRAFT_PREFIX = 2000, 1500  # A, instructions + policy / tone guide + 3 examples
B_DRAFT_SHARE = {"ssi_mismatch": 0.85, "price_quantity": 0.90, "allocation": 0.50,   # A: needs a chase
                 "unmatched_confirmation": 0.0, "insufficient_securities": 0.30, "corporate_action": 0.30}


def option_b(t: str) -> list:
    if t == "unmatched_confirmation":
        return [step("Classify and route", "small", 1, 1300 + BRK, 80)]
    facts = BRK + TRD + (SSI if t == "ssi_mismatch" else 0) + 100  # + rule-compare result
    s = [step("Classify and route", "small", 1, 1300 + BRK, 80)]
    if t == "price_quantity":
        s += [step("Extract confirmation PDF fields", "small", 1, 500 + 1500, 200),
              step("Summarise email trail", "small", EMAIL_PQ, 500 + 4000, 300)]
    s += [step("KB retrieve SOP (embed)", "embed", 1, QUERY, 0),
          step("Propose resolution, cite SOP", "large", 1, facts + SOP, 400, prefix=B_PROPOSE_PREFIX),
          step("Draft counterparty message", "large", B_DRAFT_SHARE[t], 600, 350, prefix=B_DRAFT_PREFIX)]
    return s


# ---------------------------------------------------------------- option C: Bedrock Agents
# Each orchestration turn re-sends template + instructions + action-group schemas (cacheable) plus
# the growing scratchpad of earlier tool calls and observations. Model writes a rationale
# (reasoning, output-priced) and a tool call each turn; the last turn writes proposal + draft.
C_PREFIX = 1500 + 1000 + 1500    # A, default orchestration template + instructions + 7 tool schemas
C_REASON, C_CALL, C_FINAL = 250, 80, 750  # A, per-turn rationale, tool-call JSON, final output
C_ESCALATED_EXTRA = (0.35, 2)    # S 35% escalated; A they take 2 more turns (re-check, ask senior)
C_TURN_CAP = 8                   # guardrail: max calls per break

# tool calls per break type, in order; observation sizes in tokens (M where measured, else A)
def obs_tokens(kind: str) -> int:
    return {"trade": TRD, "ssi": SSI, "ssi_history": SSI * 2, "sop": SOP, "confirmation_pdf": 1500,
            "allocations": TRD * 3, "positions": 400, "event_notice": 800, "email_trail": 4000}[kind]



C_PATH = {
    "ssi_mismatch": ["trade", "ssi", "ssi_history", "sop"],
    "price_quantity": ["trade", "confirmation_pdf", "sop"],
    "allocation": ["trade", "allocations", "sop"],
    "insufficient_securities": ["positions", "sop"],          # answer only, no proposal
    "corporate_action": ["event_notice", "sop", "sop"],       # two SOP searches
    "unmatched_confirmation": None,                          # rule, no agent
}


def option_c(t: str) -> list:
    path = C_PATH[t]
    if path is None:
        return [step("Route to reminder rule (small classify)", "small", 1, 1300 + BRK, 80)]
    s, extra_share, extra_turns = [], *C_ESCALATED_EXTRA

    def loop(obs: list, share: float, label: str):
        pad = 0
        for i, o in enumerate(obs + [None]):  # one turn per tool call, plus the final answer turn
            final = o is None
            s.append(step(f"{label} turn {i + 1}{' (final)' if final else ''}", "large", share,
                          BRK + pad, C_FINAL if final else C_CALL, prefix=C_PREFIX, reasoning=C_REASON))
            if not final:
                pad += C_REASON + C_CALL + obs_tokens(o)

    base = list(path)
    if t == "price_quantity":  # email trail branch for the measured share
        loop(base, 1 - EMAIL_PQ, "Loop")
        loop(base[:2] + ["email_trail"] + base[2:], EMAIL_PQ, "Loop+email")
    else:
        loop(base, 1, "Loop")
    # escalated breaks: two extra turns re-reading the full scratchpad
    pad = sum(C_REASON + C_CALL + obs_tokens(o) for o in path)
    for k in range(extra_turns):
        s.append(step(f"Escalation turn +{k + 1}", "large", extra_share, BRK + pad + k * 700, C_CALL,
                      prefix=C_PREFIX, reasoning=C_REASON))
    s.append(step("KB retrieve SOP (embed)", "embed", 1, QUERY, 0, calls=path.count("sop")))
    turns = len(path) + 1 + extra_turns
    assert turns <= C_TURN_CAP, (t, turns)
    return s


OPTIONS = {"A": ("Bedrock Knowledge Bases", option_a),
           "B": ("Bedrock Flows", option_b),
           "C": ("Bedrock Agents", option_c)}


# ---------------------------------------------------------------- pricing
def price(st: dict, cache_hit=None, cache_on=True) -> dict:
    m = MODELS[st["model"]]
    hit = CACHE_HIT if cache_hit is None else cache_hit
    n = st["share"] * st["calls"]
    cacheable = cache_on and st["prefix"] >= m["min_cache"]
    fresh = st["fresh"] + (0 if cacheable else st["prefix"])
    cr = st["prefix"] * hit if cacheable else 0
    cw = st["prefix"] * (1 - hit) if cacheable else 0
    tok = {"in": fresh * n, "cache_read": cr * n, "cache_write": cw * n,
           "out": st["out"] * n, "reasoning": st["reasoning"] * n}
    usd = (tok["in"] * m["in"] + tok["cache_read"] * m["cr"] + tok["cache_write"] * m["cw"]
           + (tok["out"] + tok["reasoning"]) * m["out"]) / 1e6
    return {**tok, "usd": usd, "model": st["model"]}


def per_type(opt: str, **kw) -> dict:
    return {t: [dict(s, **price(s, **kw)) for s in OPTIONS[opt][1](t)] for t in MIX}


def summary(opt: str, mix=MIX, volume=BREAKS_PER_DAY, **kw) -> dict:
    pt = per_type(opt, **kw)
    keys = ["in", "cache_read", "cache_write", "out", "reasoning", "usd"]
    per_break = {k: sum(mix[t] * sum(s[k] for s in pt[t]) for t in mix) / sum(mix.values()) for k in keys}
    by_model = {}
    for t in mix:
        for s in pt[t]:
            b = by_model.setdefault(s["model"], dict.fromkeys(keys, 0.0))
            for k in keys:
                b[k] += mix[t] * s[k] / sum(mix.values())
    month = volume * DAYS_PER_MONTH
    return {"per_break": per_break, "by_model": by_model, "breaks_month": month,
            "month_usd": per_break["usd"] * month,
            "type_usd": {t: sum(s["usd"] for s in pt[t]) for t in MIX}, "steps": pt}


# ---------------------------------------------------------------- output
def f(x, d=0):
    return f"{x:,.{d}f}"


def render() -> str:
    out = []
    p = lambda *a: out.append(" ".join(str(x) for x in a))
    p(f"Measured (M): break {BRK}, trade {TRD}, SSI {SSI} tokens; email trail {EMAIL_PQ:.0%} of price/qty; "
      f"mix {', '.join(f'{k} {v:.0%}' for k, v in M['mix'].items())}\n")
    base = {o: summary(o) for o in OPTIONS}

    for o, (svc, _) in OPTIONS.items():
        p(f"### Option {o} steps ({svc}), tokens per break of each type\n")
        p("| Break type | Step | Model | Runs | Input | Cache read | Cache write | Output | Reasoning | $ / break |")
        p("|---|---|---|---:|---:|---:|---:|---:|---:|---:|")
        for t in MIX:
            for s in base[o]["steps"][t]:
                p(f"| {t} | {s['name']} | {s['model']} | {s['share'] * s['calls']:.2f} | {f(s['in'])} | "
                  f"{f(s['cache_read'])} | {f(s['cache_write'])} | {f(s['out'])} | {f(s['reasoning'])} | {s['usd']:.4f} |")
        p("")

    p("### Monthly tokens and cost (1,200 breaks/day x 22 days = 26,400 breaks)\n")
    p("| Option | Model | Input M | Cache read M | Cache write M | Output M | Reasoning M | $ / month |")
    p("|---|---|---:|---:|---:|---:|---:|---:|")
    for o, sm in base.items():
        for mdl, b in sm["by_model"].items():
            k = sm["breaks_month"] / 1e6
            p(f"| {o} | {MODELS[mdl]['name']} | {b['in'] * k:.1f} | {b['cache_read'] * k:.1f} | "
              f"{b['cache_write'] * k:.1f} | {b['out'] * k:.2f} | {b['reasoning'] * k:.2f} | {f(b['usd'] * sm['breaks_month'])} |")
        p(f"| **{o}** | **total** | | | | | | **{f(sm['month_usd'])}** |")
    p("")

    p("### Compare\n")
    pilot_mix = {t: MIX[t] for t in ("ssi_mismatch", "price_quantity")}
    p("| | A | B | C |\n|---|---:|---:|---:|")
    row = lambda label, fn: p(f"| {label} | " + " | ".join(fn(o) for o in OPTIONS) + " |")
    row("$ per break (desk mix)", lambda o: f"{base[o]['per_break']['usd']:.4f}")
    row("₹ per break (desk mix)", lambda o: f"{base[o]['per_break']['usd'] * USD_INR:.2f}")
    row("$ per month, desk (1,200/day)", lambda o: f(base[o]["month_usd"]))
    row("$ per year, desk", lambda o: f(base[o]["month_usd"] * 12))
    row("₹ per year, desk", lambda o: f"₹{base[o]['month_usd'] * 12 * USD_INR / 1e6:.2f}M")
    ps = {o: summary(o, mix=pilot_mix, volume=BREAKS_PER_DAY * PILOT_SHARE) for o in OPTIONS}
    row("₹ per break, pilot slice (SSI + price/qty)", lambda o: f"{ps[o]['per_break']['usd'] * USD_INR:.2f}")
    row("$ per month, pilot slice (540/day)", lambda o: f(ps[o]["month_usd"]))
    row("Model calls per break (desk mix)", lambda o: f"{sum(MIX[t] * sum(s['share'] * s['calls'] for s in base[o]['steps'][t] if s['model'] != 'embed') for t in MIX):.1f}")
    p("")
    p("| ₹ per break by type | A | B | C |\n|---|---:|---:|---:|")
    for t in MIX:
        row(t, lambda o, t=t: f"{base[o]['type_usd'][t] * USD_INR:.2f}")
    p("")

    # sensitivity: change one input at a time
    global CACHE_HIT
    p("### Sensitivity ($ per month, desk)\n")
    p("| Change (one at a time) | A | B | C |\n|---|---:|---:|---:|")
    row("Base case", lambda o: f(base[o]["month_usd"]))

    def sens(label, mutate, **kw):
        g = globals()
        saved = {k: copy.deepcopy(g[k]) for k in ("MODELS", "SOP", "A_Q_PER_BREAK", "C_PREFIX",
                                                   "C_PATH", "B_PROPOSE_PREFIX", "option_b")}
        mutate(g)
        res = {o: summary(o, **kw)["month_usd"] for o in OPTIONS}
        g.update(saved)
        row(label, lambda o: f"{f(res[o])} ({(res[o] / base[o]['month_usd'] - 1):+.0%})")

    sens("Prompt caching off", lambda g: None, cache_on=False)
    sens("Cache hit rate 50% (not 90%)", lambda g: None, cache_hit=0.5)

    def sop2(g):
        g["SOP"] = SOP * 2
    sens("Retrieved SOP text doubles (10 chunks)", sop2)

    def b_reason(g):
        orig = option_b
        def ob(t):
            return [dict(s, reasoning=1024) if s["name"].startswith("Propose") else s for s in orig(t)]
        g["option_b"] = ob
        g["OPTIONS"]["B"] = ("Bedrock Flows", ob)
    sens("B: extended thinking on propose (1,024 budget)", b_reason)
    OPTIONS["B"] = ("Bedrock Flows", option_b)

    def big(g):
        g["MODELS"]["small"] = dict(MODELS["large"])
    sens("Small steps on the large model", big)

    def prem(g):
        for k in ("small", "large"):
            for q in ("in", "out", "cw", "cr"):
                g["MODELS"][k][q] = MODELS[k][q] * 1.10
    sens("+10% regional / geo inference price", prem)

    def aq(g):
        g["A_Q_PER_BREAK"] = 5
    sens("A: 5 questions per break (not 3)", aq)

    def cturn(g):
        g["C_PATH"] = {k: (None if v is None else v + ["trade"]) for k, v in C_PATH.items()}
    sens("C: one extra tool call on every loop", cturn)
    sens("Volume +15% (one year of growth)", lambda g: None, volume=BREAKS_PER_DAY * 1.15)
    return "\n".join(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.json:
        print(json.dumps({o: {k: v for k, v in summary(o).items() if k != "steps"} for o in OPTIONS}, indent=1))
    else:
        print(render())
