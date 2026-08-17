from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class CategoryType(str, Enum):
    ESSENTIAL = "essential"
    NON_ESSENTIAL = "non_essential"


class OptimizationPotential(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class ExpenseCategory(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    name: str
    description: str

    type: CategoryType
    optimization_potential: OptimizationPotential
    active: bool = True