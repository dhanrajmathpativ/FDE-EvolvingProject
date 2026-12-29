"""Agent graph (increment 2.6).

Reference nodes: intake -> classify -> extract -> retrieve_sop -> lookup -> propose
-> approve (human interrupt, 2.8) -> act -> log. Escalate when unsure or low confidence.
"""


def build_graph():
    """Return the compiled LangGraph graph. Add `langgraph` with `uv add langgraph` first."""
    raise NotImplementedError("Sprint 2, increment 2.6")
