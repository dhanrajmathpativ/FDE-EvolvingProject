"""Retrieve SOP passages. Every answer must cite document and section (increment 2.3)."""

from pydantic import BaseModel


class Citation(BaseModel):
    document: str
    section: str
    text: str


def retrieve(question: str, top_k: int = 5) -> list[Citation]:
    raise NotImplementedError("Sprint 2, increment 2.3")
