"""MCP server: `get_ssi` over the mock SSI REST app (read-only).

SSI data is classified confidential. Account numbers must never appear in logs or traces (3.7).
"""


def get_ssi(counterparty: str) -> dict:
    """Return standing settlement instructions for ``counterparty``. Read-only."""
    raise NotImplementedError("Sprint 2, increments 2.2 and 2.7")
