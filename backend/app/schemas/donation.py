from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.models.donation import DonationStatus


class DonationBase(BaseModel):
    category: str = Field(min_length=1, max_length=120)
    description: str = Field(min_length=1, max_length=500)
    quantity: float = Field(gt=0)
    unit: str = Field(min_length=1, max_length=50)
    expiration_date: date
    location: str = Field(min_length=1, max_length=200)
    status: DonationStatus = DonationStatus.DISPONIVEL
    institution_id: int | None = None

    @field_validator("category", "description", "unit", "location")
    @classmethod
    def strip_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Campo obrigatório")
        return value


class DonationCreate(DonationBase):
    pass


class DonationUpdate(BaseModel):
    category: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, min_length=1, max_length=500)
    quantity: float | None = Field(default=None, gt=0)
    unit: str | None = Field(default=None, min_length=1, max_length=50)
    expiration_date: date | None = None
    location: str | None = Field(default=None, min_length=1, max_length=200)
    status: DonationStatus | None = None
    institution_id: int | None = None

    @field_validator("category", "description", "unit", "location")
    @classmethod
    def strip_optional_text(cls, value: str | None) -> str | None:
        if value is None:
            return value
        value = value.strip()
        if not value:
            raise ValueError("Campo obrigatório")
        return value


class DonationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category: str
    description: str
    quantity: float
    unit: str
    expiration_date: date
    location: str
    status: DonationStatus
    institution_id: int | None
    created_at: datetime


class DonationReadWithInstitution(DonationRead):
    institution_name: str | None = None
