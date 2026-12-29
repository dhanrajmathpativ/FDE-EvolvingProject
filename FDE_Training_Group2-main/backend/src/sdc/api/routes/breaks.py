"""Break queue for the ops console."""

from fastapi import APIRouter

from sdc.api.deps import Desk
from sdc.domain.models import Break, BreakStatus, BreakType, Proposal, ProposalCreate

router = APIRouter(prefix="/breaks")


@router.get("", response_model=list[Break])
def list_breaks(
    desk: Desk, break_type: BreakType | None = None, status: BreakStatus | None = None
) -> list[Break]:
    return desk.list_breaks(break_type=break_type, status=status)


@router.get("/{break_id}", response_model=Break)
def get_break(break_id: str, desk: Desk) -> Break:
    return desk.get_break(break_id)


@router.post("/{break_id}/proposals", response_model=Proposal, status_code=201)
def create_proposal(break_id: str, body: ProposalCreate, desk: Desk) -> Proposal:
    # TODO(Sprint 2, 2.6): the LangGraph agent's `propose` node calls this.
    return desk.create_proposal(break_id, body)
