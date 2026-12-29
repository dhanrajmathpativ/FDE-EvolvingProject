"""Structured triage call (increment 2.1).

Acceptance: the Converse API returns valid JSON matching ``TriageResult``; 100% valid on 20 sample
breaks with retry on invalid output; tokens and cost logged per call.
"""

from sdc.domain.models import Break, TriageResult


def classify(break_record: Break) -> TriageResult:
    raise NotImplementedError("Sprint 2, increment 2.1")
