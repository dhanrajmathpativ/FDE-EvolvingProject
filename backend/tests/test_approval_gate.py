"""The approval gate: nothing is sent or written without human approval (unapproved writes = 0)."""

import pytest
from fastapi.testclient import TestClient

from sdc.domain.models import ProposalCreate, ProposalStatus
from sdc.services.desk import ConflictError, DeskService

DRAFT = ProposalCreate(summary="Ask counterparty to re-affirm", draft_message="Dear team, ...")
PAYMENT_CHANGE = ProposalCreate(
    summary="Update SSI", draft_message="Please confirm new SSI", changes_payment_details=True
)


def test_unapproved_proposal_cannot_execute_and_attempt_is_audited(desk: DeskService) -> None:
    proposal = desk.create_proposal("BRK-0004", DRAFT)

    with pytest.raises(ConflictError):
        desk.execute(proposal.id, actor="copilot")

    actions = [e.action for e in desk.audit_trail(proposal.id)]
    assert actions == ["proposal_created", "execute_blocked"]


def test_single_approval_allows_execution(desk: DeskService) -> None:
    proposal = desk.create_proposal("BRK-0004", DRAFT)

    desk.approve(proposal.id, "analyst.a")
    executed = desk.execute(proposal.id, actor="analyst.a")

    assert executed.status == ProposalStatus.EXECUTED
    assert desk.get_break("BRK-0004").status == "resolved"


def test_payment_detail_change_needs_two_distinct_approvers(desk: DeskService) -> None:
    proposal = desk.create_proposal("BRK-0001", PAYMENT_CHANGE)

    desk.approve(proposal.id, "analyst.a")
    assert proposal.status == ProposalStatus.PENDING_APPROVAL
    with pytest.raises(ConflictError):
        desk.approve(proposal.id, "analyst.a")

    desk.approve(proposal.id, "senior.b")
    assert proposal.status == ProposalStatus.APPROVED


def test_proposer_cannot_approve_own_proposal(desk: DeskService) -> None:
    proposal = desk.create_proposal("BRK-0004", DRAFT)

    with pytest.raises(ConflictError):
        desk.approve(proposal.id, "copilot")


def test_rejection_reopens_break_and_is_kept_for_audit(desk: DeskService) -> None:
    proposal = desk.create_proposal("BRK-0004", DRAFT)

    desk.reject(proposal.id, "analyst.a", "Wrong counterparty reference")

    assert desk.get_break("BRK-0004").status == "open"
    assert desk.list_proposals("BRK-0004")[0].rejection_reason == "Wrong counterparty reference"
    assert desk.audit_trail(proposal.id)[-1].action == "rejected"
    with pytest.raises(ConflictError):
        desk.execute(proposal.id, actor="analyst.a")


def test_only_one_pending_proposal_per_break(desk: DeskService) -> None:
    desk.create_proposal("BRK-0004", DRAFT)

    with pytest.raises(ConflictError):
        desk.create_proposal("BRK-0004", DRAFT)


def test_api_flow_blocks_then_allows_execution(client: TestClient) -> None:
    created = client.post("/api/breaks/BRK-0002/proposals", json=DRAFT.model_dump())
    assert created.status_code == 201
    pid = created.json()["id"]

    blocked = client.post(f"/api/proposals/{pid}/execute", json={"actor": "copilot"})
    assert blocked.status_code == 409

    approved = client.post(f"/api/proposals/{pid}/approve", json={"approver": "analyst.a"})
    assert approved.json()["status"] == "approved"

    executed = client.post(f"/api/proposals/{pid}/execute", json={"actor": "analyst.a"})
    assert executed.status_code == 200
    assert executed.json()["status"] == "executed"

    audit = client.get("/api/audit", params={"entity_id": pid}).json()
    assert [e["action"] for e in audit] == [
        "proposal_created",
        "execute_blocked",
        "approved",
        "executed",
    ]
