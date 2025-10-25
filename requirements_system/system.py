from __future__ import annotations
from typing import Dict

from .models import (
    MONTHLY_STATUS_FLOW,
    ITERATIVE_STATUS_FLOW,
    Requirement,
    RequirementStatus,
    RequirementType,
    User,
    UserRole,
)


class RequirementSystem:
    """Manage requirements and enforce role based operations."""

    def __init__(self) -> None:
        self._requirements: Dict[str, Requirement] = {}
        self._counter = 0

    # --- helpers -------------------------------------------------
    def _generate_code(self) -> str:
        self._counter += 1
        return f"REQ-{self._counter:04d}"

    def _status_flow(self, requirement: Requirement):
        return MONTHLY_STATUS_FLOW if requirement.type is RequirementType.MONTHLY else ITERATIVE_STATUS_FLOW

    # --- operations ----------------------------------------------
    def create_requirement(
        self,
        user: User,
        title: str,
        description: str,
        priority: int,
        req_type: RequirementType = RequirementType.MONTHLY,
        parent_code: str | None = None,
    ) -> Requirement:
        if user.role not in (UserRole.BUSINESS, UserRole.PRODUCT_MANAGER):
            raise PermissionError("user cannot create requirements")

        if req_type is RequirementType.ITERATIVE:
            if parent_code is None:
                raise ValueError("iterative requirements must specify parent code")
            parent = self._requirements.get(parent_code)
            if parent is None or parent.type is not RequirementType.MONTHLY:
                raise ValueError("invalid parent requirement")
            title = parent.title
            description = parent.description
            priority = parent.priority

        code = self._generate_code()
        requirement = Requirement(
            code=code,
            title=title,
            description=description,
            priority=priority,
            type=req_type,
            parent_code=parent_code,
        )
        self._requirements[code] = requirement
        return requirement

    def set_priority(self, user: User, code: str, priority: int) -> None:
        if user.role not in (UserRole.BUSINESS, UserRole.PRODUCT_MANAGER):
            raise PermissionError("user cannot set priority")
        requirement = self._requirements[code]
        requirement.priority = priority

    def transition_status(self, user: User, code: str, new_status: RequirementStatus) -> None:
        if user.role is not UserRole.PRODUCT_MANAGER:
            raise PermissionError("only product managers can transition status")
        requirement = self._requirements[code]
        flow = self._status_flow(requirement)
        if new_status not in flow:
            raise ValueError("invalid status for requirement type")
        index = flow.index(requirement.status)
        expected = flow[index + 1] if index + 1 < len(flow) else None
        if expected is None or new_status != expected:
            raise ValueError("status transition out of order")
        requirement.status = new_status

    # --- query ----------------------------------------------------
    def get_requirement(self, code: str) -> Requirement:
        return self._requirements[code]
