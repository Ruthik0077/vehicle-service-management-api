from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Vehicle(Base):
    __tablename__ = "vehicles"
    __table_args__ = (UniqueConstraint("registration_number", name="uq_vehicle_registration"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    registration_number: Mapped[str] = mapped_column(String(20), index=True)
    manufacturer: Mapped[str] = mapped_column(String(80))
    model: Mapped[str] = mapped_column(String(80))
    year: Mapped[int]
    vin: Mapped[str | None] = mapped_column(String(17), unique=True, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    owner: Mapped["User"] = relationship(back_populates="vehicles")
    bookings: Mapped[list["ServiceBooking"]] = relationship(back_populates="vehicle", cascade="all, delete-orphan")


from app.models.booking import ServiceBooking  # noqa: E402
from app.models.user import User  # noqa: E402

