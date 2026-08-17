from decimal import Decimal
from pydantic import BaseModel


class ExpenseAnalysisInput(BaseModel):

    name: str

    description: str

    period: str

    current_amount: Decimal
    baseline_amount: Decimal

    variation_percentage: float

    trend_score: float
    anomaly_score: float
    drift_score: float

    transaction_count: int

    essential: bool

    optimization_potential: float

    potential_saving: Decimal



class FinancialAnalysisInput(BaseModel):

    period: str

    income: Decimal

    total_expenses: Decimal

    current_savings: Decimal

    expenses: list[ExpenseAnalysisInput]