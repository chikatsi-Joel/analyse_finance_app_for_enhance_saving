from decimal import Decimal
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class BudgetRecommendation(BaseModel):

    id: UUID = Field(default_factory=uuid4)

    category_id: UUID

    current_budget: Decimal

    recommended_budget: Decimal

    reduction_amount: Decimal

    reduction_percentage: float

    savings_contribution: Decimal

    opportunity_score: float

    confidence_score: float