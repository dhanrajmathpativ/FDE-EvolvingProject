"""Human approval gate: approve, reject, execute."""

from fastapi import APIRouter

from sdc.api.deps import Desk
from sdc.domain.models import ApprovalRequest, ExecuteRequest, Proposal, RejectionRequest

router = APIRouter(prefix="/proposals")


@router.get("", response_model=list[Proposal])
def list_proposals(desk: Desk, break_id: str | None = None) -> list[Proposal]:
    return desk.list_proposals(break_id=break_id)


@router.get("/{proposal_id}", response_model=Proposal)
def get_proposal(proposal_id: str, desk: Desk) -> Proposal:
    return desk.get_proposal(proposal_id)


@router.post("/{proposal_id}/approve", response_model=Proposal)
def approve(proposal_id: str, body: ApprovalRequest, desk: Desk) -> Proposal:
    return desk.approve(proposal_id, body.approver)


@router.post("/{proposal_id}/reject", response_model=Proposal)
def reject(proposal_id: str, body: RejectionRequest, desk: Desk) -> Proposal:
    return desk.reject(proposal_id, body.reviewer, body.reason)


@router.post("/{proposal_id}/execute", response_model=Proposal)
def execute(proposal_id: str, body: ExecuteRequest, desk: Desk) -> Proposal:
    return desk.execute(proposal_id, actor=body.actor)
