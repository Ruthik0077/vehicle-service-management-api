from datetime import datetime

from pydantic import BaseModel, Field, field_validator


class VehicleCreate(BaseModel):
    registration_number: str = Field(min_length=4, max_length=20)
    manufacturer: str = Field(min_length=2, max_length=80)
    model: str = Field(min_length=1, max_length=80)
    year: int = Field(ge=1980, le=2100)
    vin: str | None = Field(default=None, min_length=17, max_length=17)

    @field_validator("registration_number")
    @classmethod
    def normalize_registration(cls, value: str) -> str:
        return value.replace(" ", "").upper()


class VehicleRead(VehicleCreate):
    id: int
    owner_id: int
    created_at: datetime

    model_config = {"from_attributes": True}

