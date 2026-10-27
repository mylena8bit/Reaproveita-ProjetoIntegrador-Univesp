from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class InstitutionBase(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1, max_length=500)
    address: str = Field(min_length=1, max_length=255)
    phone: str = Field(min_length=1, max_length=40)
    email: str = Field(min_length=1, max_length=120)

    @field_validator("name", "description", "address", "phone", "email")
    @classmethod
    def strip_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Campo obrigatório")
        return value


class InstitutionCreate(InstitutionBase):
    pass


class InstitutionUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = Field(default=None, min_length=1, max_length=500)
    address: str | None = Field(default=None, min_length=1, max_length=255)
    phone: str | None = Field(default=None, min_length=1, max_length=40)
    email: str | None = Field(default=None, min_length=1, max_length=120)

    @field_validator("name", "description", "address", "phone", "email")
    @classmethod
    def strip_optional_text(cls, value: str | None) -> str | None:
        if value is None:
            return value
        value = value.strip()
        if not value:
            raise ValueError("Campo obrigatório")
        return value


class InstitutionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str
    address: str
    phone: str
    email: str
    created_at: datetime
