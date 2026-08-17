from decimal import Decimal
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class BudgetItem(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    category_id: UUID

    amount: Decimal = Field(gt=0)


class MonthlyBudget(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    year: int
    month: int

    expected_income: Decimal = Field(ge=0)

    items: list[BudgetItem] = Field(default_factory=list)

    target_savings: Decimal = Field(default=Decimal("0"), ge=0)