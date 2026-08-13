from datetime import date, datetime

from pydantic import BaseModel, Field

from app.models.booking import BookingStatus, ServiceType


class BookingCreate(BaseModel):
    vehicle_id: int
    service_type: ServiceType
    preferred_date: date
    description: str = Field(min_length=5, max_length=1000)
    service_center: str = Field(min_length=2, max_length=150)


class BookingStatusUpdate(BaseModel):
    status: BookingStatus


class BookingRead(BaseModel):
    id: int
    vehicle_id: int
    service_type: ServiceType
    preferred_date: date
    description: str
    service_center: str
    status: BookingStatus
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}

