"""MCP server: `get_trade` over the mock trade capture REST app (read-only)."""


def get_trade(trade_id: str) -> dict:
    """Return the booked trade for ``trade_id``. Read-only."""
    raise NotImplementedError("Sprint 2, increments 2.2 and 2.7")
