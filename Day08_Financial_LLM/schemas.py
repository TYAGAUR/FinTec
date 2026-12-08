from pydantic import BaseModel, Field
from typing import Optional


class FinancialReport(BaseModel):

    company_name: str

    revenue: Optional[float] = None

    operating_expenses: Optional[float] = None

    net_profit: Optional[float] = None

    total_assets: Optional[float] = None

    total_liabilities: Optional[float] = None

    currency: str = Field(default="INR")