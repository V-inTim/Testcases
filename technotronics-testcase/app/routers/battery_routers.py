import logging

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.schemas.battery_schemas import Battery, BatteryCreate, BatteryUpdate
from app.services.battery_service import BatteryService
from app.database import get_async_session


router = APIRouter()


@router.get("/", response_model=list[Battery], status_code=status.HTTP_200_OK)
async def get_batteries(
    db: Session = Depends(get_async_session),
):
    """Retrieve batteries."""
    battery_service = BatteryService(db)
    return await battery_service.get_all()


@router.post("/", response_model=Battery, status_code=status.HTTP_201_CREATED)
async def create_battery(
    battery_create: BatteryCreate,
    db: Session = Depends(get_async_session)
):
    """Create new battery."""
    battery_service = BatteryService(db)
    return await battery_service.create(battery_create)


@router.get(
    "/{battery_id}",
    response_model=Battery,
    status_code=status.HTTP_200_OK,
)
async def read_battery(
    battery_id: int,
    db: Session = Depends(get_async_session),
):
    """Get battery by ID."""
    battery_service = BatteryService(db)
    return await battery_service.get_by_id(battery_id)


@router.put(
    "/{battery_id}",
    response_model=Battery,
    status_code=status.HTTP_200_OK,
)
async def update_battery(
    battery_id: int,
    battery_update: BatteryUpdate,
    db: Session = Depends(get_async_session),
):
    """Update battery."""
    battery_service = BatteryService(db)
    return await battery_service.update(battery_id, battery_update)


@router.delete("/{battery_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_battery(
    battery_id: int,
    db: Session = Depends(get_async_session),
):
    """Delete battery."""
    battery_service = BatteryService(db)
    await battery_service.delete(battery_id)


batteries_router = router
