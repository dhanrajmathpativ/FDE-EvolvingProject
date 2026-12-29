"""In-memory break desk with a human approval gate.

The gate holds from day one, before any model is wired in:

* A proposal never acts on its own. It must be approved by a human who did not propose it.
* Payment-detail changes need two distinct approvers (four-eyes).
* ``execute`` refuses anything that is not approved, and logs the blocked attempt
  (success criterion: unapproved writes = 0).
* Every action, including rejections, lands in the audit trail.

State lives in memory for now. Swap in a real store when the architecture (2.9) says which.
"""

import json
from datetime import UTC, datetime
from itertools import count
from pathlib import Path

from sdc.domain.models import (
    AuditEvent,
    Break,
    BreakStatus,
    BreakType,
    Proposal,
    ProposalCreate,
    ProposalStatus,
)


class NotFoundError(Exception):
    pass


class ConflictError(Exception):
    pass


def _now() -> datetime:
    return datetime.now(UTC)


class DeskService:
    def __init__(self, breaks: list[Break]) -> None:
        self._breaks: dict[str, Break] = {b.id: b for b in breaks}
        self._proposals: dict[str, Proposal] = {}
        self._audit: list[AuditEvent] = []
        self._ids = count(1)

    @classmethod
    def from_data_dir(cls, data_dir: Path) -> "DeskService":
        path = data_dir / "sample" / "breaks.json"
        if not path.exists():
            return cls([])
        raw = json.loads(path.read_text(encoding="utf-8"))
        return cls([Break.model_validate(item) for item in raw])

    # --- Breaks -------------------------------------------------------------------------------

    def list_breaks(
        self, break_type: BreakType | None = None, status: BreakStatus | None = None
    ) -> list[Break]:
        items = sorted(self._breaks.values(), key=lambda b: b.opened_at)
        return [
            b
            for b in items
            if (break_type is None or b.break_type == break_type)
            and (status is None or b.status == status)
        ]

    def get_break(self, break_id: str) -> Break:
        try:
            return self._breaks[break_id]
        except KeyError:
            raise NotFoundError(f"Break {break_id} not found") from None

    # --- Proposals and the approval gate ------------------------------------------------------

    def list_proposals(self, break_id: str | None = None) -> list[Proposal]:
        return [p for p in self._proposals.values() if break_id is None or p.break_id == break_id]

    def get_proposal(self, proposal_id: str) -> Proposal:
        try:
            return self._proposals[proposal_id]
        except KeyError:
            raise NotFoundError(f"Proposal {proposal_id} not found") from None

    def create_proposal(self, break_id: str, data: ProposalCreate) -> Proposal:
        brk = self.get_break(break_id)
        if brk.status != BreakStatus.OPEN:
            raise ConflictError(f"Break {break_id} is {brk.status}, not open")
        proposal = Proposal(
            **data.model_dump(), id=f"P-{next(self._ids):04d}", break_id=break_id, created_at=_now()
        )
        self._proposals[proposal.id] = proposal
        brk.status = BreakStatus.PENDING_APPROVAL
        self._log(data.proposed_by, "proposal_created", proposal.id, f"break={break_id}")
        return proposal

    def approve(self, proposal_id: str, approver: str) -> Proposal:
        proposal = self._pending(proposal_id)
        if approver == proposal.proposed_by:
            raise ConflictError("The proposer cannot approve their own proposal")
        if approver in proposal.approvals:
            raise ConflictError(f"{approver} has already approved; a different person is needed")
        proposal.approvals.append(approver)
        if len(proposal.approvals) >= proposal.required_approvals:
            proposal.status = ProposalStatus.APPROVED
        self._log(
            approver,
            "approved",
            proposal.id,
            f"{len(proposal.approvals)}/{proposal.required_approvals} approvals",
        )
        return proposal

    def reject(self, proposal_id: str, reviewer: str, reason: str) -> Proposal:
        proposal = self._pending(proposal_id)
        proposal.status = ProposalStatus.REJECTED
        proposal.rejection_reason = reason
        self._breaks[proposal.break_id].status = BreakStatus.OPEN
        self._log(reviewer, "rejected", proposal.id, reason)
        return proposal

    def execute(self, proposal_id: str, actor: str) -> Proposal:
        """Send the message / write the batch line. Only ever for approved proposals."""
        proposal = self.get_proposal(proposal_id)
        if proposal.status != ProposalStatus.APPROVED:
            self._log(actor, "execute_blocked", proposal.id, f"status={proposal.status}")
            raise ConflictError(f"Proposal {proposal_id} is {proposal.status}; approval required")
        # TODO(Sprint 2, 2.8 / Sprint 3, 3.4): send via ops console or write the batch file.
        proposal.status = ProposalStatus.EXECUTED
        self._breaks[proposal.break_id].status = BreakStatus.RESOLVED
        self._log(actor, "executed", proposal.id)
        return proposal

    # --- Audit --------------------------------------------------------------------------------

    def audit_trail(self, entity_id: str | None = None) -> list[AuditEvent]:
        return [e for e in self._audit if entity_id is None or e.entity_id == entity_id]

    def _pending(self, proposal_id: str) -> Proposal:
        proposal = self.get_proposal(proposal_id)
        if proposal.status != ProposalStatus.PENDING_APPROVAL:
            raise ConflictError(f"Proposal {proposal_id} is {proposal.status}, not pending")
        return proposal

    def _log(self, actor: str, action: str, entity_id: str, detail: str = "") -> None:
        self._audit.append(
            AuditEvent(at=_now(), actor=actor, action=action, entity_id=entity_id, detail=detail)
        )
