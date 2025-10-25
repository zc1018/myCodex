import pytest

from requirements_system.models import (
    RequirementStatus,
    RequirementType,
    User,
    UserRole,
)
from requirements_system.system import RequirementSystem


def test_business_create_and_set_priority():
    system = RequirementSystem()
    business = User(name="biz", role=UserRole.BUSINESS)
    req = system.create_requirement(
        business, "需求A", "描述", priority=1, req_type=RequirementType.MONTHLY
    )
    system.set_priority(business, req.code, 3)
    assert system.get_requirement(req.code).priority == 3
    with pytest.raises(PermissionError):
        system.transition_status(business, req.code, RequirementStatus.DEMAND_COMPLETED)


def test_product_manager_full_flow_and_iteration():
    system = RequirementSystem()
    pm = User(name="pm", role=UserRole.PRODUCT_MANAGER)
    monthly = system.create_requirement(
        pm, "月度需求", "描述", priority=2, req_type=RequirementType.MONTHLY
    )
    system.transition_status(pm, monthly.code, RequirementStatus.DEMAND_COMPLETED)
    system.transition_status(pm, monthly.code, RequirementStatus.PENDING_PRIORITY)
    system.transition_status(pm, monthly.code, RequirementStatus.PRIORITIZED)

    iterative = system.create_requirement(
        pm,
        title="迭代需求",  # ignored, inherited from parent
        description="",
        priority=0,
        req_type=RequirementType.ITERATIVE,
        parent_code=monthly.code,
    )
    assert iterative.type is RequirementType.ITERATIVE
    assert iterative.status is RequirementStatus.IN_DEMAND
    system.transition_status(pm, iterative.code, RequirementStatus.DEMAND_COMPLETED)
