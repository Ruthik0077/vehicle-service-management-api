import enum
from datetime import date, datetime

from sqlalchemy import Date, DateTime, Enum, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class ServiceType(str, enum.Enum):
    GENERAL = "general"
    REPAIR = "repair"
    INSPECTION = "inspection"
    EMERGENCY = "emergency"


class BookingStatus(str, enum.Enum):
    REQUESTED = "requested"
    CONFIRMED = "confirmed"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class ServiceBooking(Base):
    __tablename__ = "service_bookings"

    id: Mapped[int] = mapped_column(primary_key=True)
    vehicle_id: Mapped[int] = mapped_column(ForeignKey("vehicles.id", ondelete="CASCADE"), index=True)
    service_type: Mapped[ServiceType] = mapped_column(Enum(ServiceType))
    preferred_date: Mapped[date] = mapped_column(Date)
    description: Mapped[str] = mapped_column(Text)
    service_center: Mapped[str] = mapped_column(String(150))
    status: Mapped[BookingStatus] = mapped_column(Enum(BookingStatus), default=BookingStatus.REQUESTED, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    vehicle: Mapped["Vehicle"] = relationship(back_populates="bookings")


from app.models.vehicle import Vehicle  # noqa: E402

