import datetime

from pydantic import BaseModel, ConfigDict


class UserCreate(BaseModel):
    name: str
    telegram_id: int | None = None
    home_id: int


class UserResponse(UserCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
