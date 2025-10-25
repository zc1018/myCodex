from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from typing import Optional


class UserRole(Enum):
    BUSINESS = "business"
    PRODUCT_MANAGER = "product_manager"


class RequirementType(Enum):
    MONTHLY = "monthly"
    ITERATIVE = "iterative"


class RequirementStatus(Enum):
    IN_DEMAND = "需求中"
    DEMAND_COMPLETED = "需求完成"
    PENDING_PRIORITY = "待粗排"
    PRIORITIZED = "粗排完成"
    PRD_IN_PROGRESS = "PRD 中"
    PRD_COMPLETED = "PRD 完成"
    PENDING_REVIEW = "待评审"
    REVIEWED = "评审完成"
    IN_DEVELOPMENT = "开发中"
    IN_TESTING = "测试中"
    PENDING_RELEASE = "待发布"
    ONLINE = "已上线"
    DONE = "已完成"


MONTHLY_STATUS_FLOW = [
    RequirementStatus.IN_DEMAND,
    RequirementStatus.DEMAND_COMPLETED,
    RequirementStatus.PENDING_PRIORITY,
    RequirementStatus.PRIORITIZED,
]

ITERATIVE_STATUS_FLOW = [
    RequirementStatus.IN_DEMAND,
    RequirementStatus.DEMAND_COMPLETED,
    RequirementStatus.PENDING_PRIORITY,
    RequirementStatus.PRIORITIZED,
    RequirementStatus.PRD_IN_PROGRESS,
    RequirementStatus.PRD_COMPLETED,
    RequirementStatus.PENDING_REVIEW,
    RequirementStatus.REVIEWED,
    RequirementStatus.IN_DEVELOPMENT,
    RequirementStatus.IN_TESTING,
    RequirementStatus.PENDING_RELEASE,
    RequirementStatus.ONLINE,
    RequirementStatus.DONE,
]


@dataclass
class User:
    name: str
    role: UserRole


@dataclass
class Requirement:
    code: str
    title: str
    description: str
    priority: int
    type: RequirementType
    status: RequirementStatus = RequirementStatus.IN_DEMAND
    parent_code: Optional[str] = None
