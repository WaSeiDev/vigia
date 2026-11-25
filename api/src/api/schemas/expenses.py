import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ExpenseCreate(BaseModel):
    amount: Decimal
    currency: str = Field(min_length=3, max_length=3)
    description: str | None = None
    expense_date: datetime.datetime | None = None
    user_id: int
    category_id: int


class ExpenseResponse(ExpenseCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
