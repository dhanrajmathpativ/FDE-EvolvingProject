"""Domain model for trade breaks, proposals and the audit trail."""

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, Field


class BreakType(StrEnum):
    """The six break types the Northbridge desk sees (share of volume in brackets)."""

    SSI_MISMATCH = "ssi_mismatch"  # 28%
    ALLOCATION = "allocation"  # 20%
    PRICE_QUANTITY = "price_quantity"  # 17%
    UNMATCHED_CONFIRMATION = "unmatched_confirmation"  # 15%
    INSUFFICIENT_SECURITIES = "insufficient_securities"  # 11%
    CORPORATE_ACTION = "corporate_action"  # 9%


class BreakStatus(StrEnum):
    OPEN = "open"
    PENDING_APPROVAL = "pending_approval"
    RESOLVED = "resolved"


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Break(BaseModel):
    id: str
    trade_id: str
    counterparty: str
    break_type: BreakType
    status: BreakStatus = BreakStatus.OPEN
    opened_at: datetime
    settlement_date: datetime
    value_inr: float = Field(ge=0)
    description: str


class TriageResult(BaseModel):
    """Structured triage output. Increment 2.1: the Converse call must return exactly this shape."""

    break_type: BreakType
    severity: Severity
    missing_fields: list[str] = []
    next_step: str
    confidence: float = Field(ge=0, le=1)


class ProposalStatus(StrEnum):
    PENDING_APPROVAL = "pending_approval"
    APPROVED = "approved"
    REJECTED = "rejected"
    EXECUTED = "executed"


class ProposalCreate(BaseModel):
    summary: str
    draft_message: str
    changes_payment_details: bool = False
    sources: list[str] = Field(default_factory=list, description="Cited SOPs / records")
    proposed_by: str = "copilot"


class Proposal(ProposalCreate):
    id: str
    break_id: str
    status: ProposalStatus = ProposalStatus.PENDING_APPROVAL
    approvals: list[str] = []
    rejection_reason: str | None = None
    created_at: datetime

    @property
    def required_approvals(self) -> int:
        """Four-eyes: payment-detail changes need two distinct humans (confirm with compliance)."""
        return 2 if self.changes_payment_details else 1


class ApprovalRequest(BaseModel):
    # TODO(Sprint 3, 3.5): take the approver from the authenticated identity, not the body.
    approver: str = Field(min_length=1)


class RejectionRequest(BaseModel):
    reviewer: str = Field(min_length=1)
    reason: str = Field(min_length=1)


class AuditEvent(BaseModel):
    at: datetime
    actor: str
    action: str
    entity_id: str
    detail: str = ""


class ExecuteRequest(BaseModel):
    actor: str = Field(min_length=1)
