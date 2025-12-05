from enum import Enum
from sqlmodel import SQLModel, Field
from typing import Optional


class TimeUnit(str, Enum):
    hours = "hours"
    days = "days"
    weeks = "weeks"
    months = "months"
    years = "years"


class TimeEstimate(SQLModel):
    value: int = Field(..., ge=1)
    unit: TimeUnit