from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class DestinationCreate(BaseModel):
    donation_id: int
    institution_id: int
    quantity_destined: float = Field(gt=0)
    destination_date: date
    observation: str | None = None

    @field_validator("observation")
    @classmethod
    def strip_optional_text(cls, value: str | None) -> str | None:
        if value is None:
            return value
        value = value.strip()
        return value or None


class DestinationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    donation_id: int
    institution_id: int
    quantity_destined: float
    destination_date: date
    observation: str | None
    created_at: datetime
