"""Typed agent state (increment 2.6: typed state, checkpointer, step budget, clean termination)."""

from typing import TypedDict

from sdc.domain.models import Break, Proposal, TriageResult


class AgentState(TypedDict, total=False):
    break_record: Break
    triage: TriageResult
    extracted_fields: dict[str, str]
    sop_passages: list[str]  # cited SOP chunks (2.3)
    lookups: dict[str, dict]  # trade / SSI lookups via MCP (2.7)
    proposal: Proposal
    approved: bool  # set only by the human approval interrupt (2.8)
    steps_taken: int


STEP_BUDGET = 12
