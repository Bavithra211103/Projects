from datetime import date
from pydantic import BaseModel, ConfigDict
from typing import Literal

Status = Literal["applied", "interview", "offer", "rejected"]

class ApplicationCreate(BaseModel):
    company: str
    role: str
    status: Status = "applied"
    notes: str | None = None


class ApplicationUpdate(BaseModel):
    company: str | None = None
    role: str | None = None
    status: Status | None = None
    notes: str | None = None


class ApplicationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    company: str
    role: str
    status: str
    applied_on: date
    notes: str | None
