from uuid import UUID

from pydantic import BaseModel

from .metrics import SpendingMetrics
from ..domain.category import (
    CategoryType,
    OptimizationPotential,
)


class CategoryAnalysis(BaseModel):

    category_id: UUID

    name: str
    description: str

    type: CategoryType
    optimization_potential: OptimizationPotential

    metrics: SpendingMetrics

    potential_saving: float

    opportunity_score: float

    confidence_score: float