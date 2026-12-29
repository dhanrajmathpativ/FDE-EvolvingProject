"""Audit trail, including rejected and blocked actions (compliance requirement)."""

from fastapi import APIRouter

from sdc.api.deps import Desk
from sdc.domain.models import AuditEvent

router = APIRouter(prefix="/audit")


@router.get("", response_model=list[AuditEvent])
def audit_trail(desk: Desk, entity_id: str | None = None) -> list[AuditEvent]:
    return desk.audit_trail(entity_id=entity_id)
