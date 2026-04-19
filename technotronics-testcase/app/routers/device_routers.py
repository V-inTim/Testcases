from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.schemas.device_schemas import Device, DeviceCreate, DeviceUpdate
from app.services.device_service import DeviceService
from app.database import get_async_session


router = APIRouter()


@router.get("/", response_model=list[Device], status_code=status.HTTP_200_OK)
async def get_devices(
    db: Session = Depends(get_async_session),
):
    """Retrieve devices."""
    device_service = DeviceService(db)
    return await device_service.get_all()


@router.post("/", response_model=Device, status_code=status.HTTP_201_CREATED)
async def create_device(
    device_create: DeviceCreate,
    db: Session = Depends(get_async_session)
):
    """Create new device."""
    device_service = DeviceService(db)
    return await device_service.create(device_create)


@router.get(
    "/{device_id}",
    response_model=Device,
    status_code=status.HTTP_200_OK,
)
async def read_device(
    device_id: int,
    db: Session = Depends(get_async_session),
):
    """Get device by ID."""
    device_service = DeviceService(db)
    return await device_service.get_by_id(device_id)


@router.put(
    "/{device_id}",
    response_model=Device,
    status_code=status.HTTP_200_OK,
)
async def update_device(
    device_id: int,
    device_update: DeviceUpdate,
    db: Session = Depends(get_async_session),
):
    """Update device."""
    device_service = DeviceService(db)
    return await device_service.update(device_id, device_update)


@router.delete("/{device_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_device(
    device_id: int,
    db: Session = Depends(get_async_session),
):
    """Delete device."""
    device_service = DeviceService(db)
    await device_service.delete(device_id)


devices_router = router
