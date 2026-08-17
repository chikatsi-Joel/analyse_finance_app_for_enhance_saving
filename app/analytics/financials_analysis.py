from decimal import Decimal
from pydantic import BaseModel

from .category_analysis import CategoryAnalysis
from .recommendation import BudgetRecommendation


class FinancialAnalysis(BaseModel):

    period: str

    income: Decimal

    total_expenses: Decimal

    current_savings: Decimal

    savings_rate: float

    categories: list[CategoryAnalysis]

    recommendations: list[BudgetRecommendation]

    recommended_savings: Decimal