from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user, require_staff
from app.core.database import get_db
from app.models.booking import BookingStatus, ServiceBooking
from app.models.user import User
from app.models.vehicle import Vehicle
from app.schemas.booking import BookingCreate, BookingRead, BookingStatusUpdate


router = APIRouter(prefix="/bookings", tags=["Service bookings"])


@router.post("", response_model=BookingRead, status_code=status.HTTP_201_CREATED)
def create_booking(payload: BookingCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if payload.preferred_date < date.today():
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Preferred date cannot be in the past")
    vehicle = db.scalar(select(Vehicle).where(Vehicle.id == payload.vehicle_id, Vehicle.owner_id == current_user.id))
    if vehicle is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vehicle not found")
    booking = ServiceBooking(**payload.model_dump())
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


@router.get("/me", response_model=list[BookingRead])
def list_my_bookings(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    query = (
        select(ServiceBooking)
        .join(Vehicle)
        .where(Vehicle.owner_id == current_user.id)
        .order_by(ServiceBooking.created_at.desc())
    )
    return list(db.scalars(query))


@router.patch("/{booking_id}/cancel", response_model=BookingRead)
def cancel_booking(booking_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    query = select(ServiceBooking).join(Vehicle).where(ServiceBooking.id == booking_id, Vehicle.owner_id == current_user.id)
    booking = db.scalar(query)
    if booking is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Booking not found")
    if booking.status in {BookingStatus.COMPLETED, BookingStatus.CANCELLED}:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Booking cannot be cancelled")
    booking.status = BookingStatus.CANCELLED
    db.commit()
    db.refresh(booking)
    return booking


@router.get("", response_model=list[BookingRead], dependencies=[Depends(require_staff)])
def list_all_bookings(
    booking_status: BookingStatus | None = Query(default=None, alias="status"),
    db: Session = Depends(get_db),
):
    query = select(ServiceBooking).order_by(ServiceBooking.preferred_date)
    if booking_status:
        query = query.where(ServiceBooking.status == booking_status)
    return list(db.scalars(query))


@router.patch("/{booking_id}/status", response_model=BookingRead)
def update_booking_status(
    booking_id: int,
    payload: BookingStatusUpdate,
    _: User = Depends(require_staff),
    db: Session = Depends(get_db),
):
    booking = db.get(ServiceBooking, booking_id)
    if booking is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Booking not found")
    booking.status = payload.status
    db.commit()
    db.refresh(booking)
    return booking

