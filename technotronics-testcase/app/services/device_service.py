import logging

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.models import Device
from app.schemas.device_schemas import DeviceCreate, DeviceUpdate
from app.exceptions import (
    NotFoundHTTPException,
    AlreadyExistHTTPException,
)


class DeviceService:
    """Device repository."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.logger = logging.getLogger("DeviceService")

    async def _get_or_404(self, battery_id: int) -> Device:
        """Get battery or raise exception."""
        self.logger.info('Checking the existence of a device with this id')
        battery = await self.db.get(Device, battery_id)
        if not battery:
            raise NotFoundHTTPException()
        return battery

    async def _check_name_unique(
        self,
        name: str,
        exclude_id: int = None,
    ) -> None:
        """Check the name for uniqueness."""
        self.logger.info('Check name for uniqueness')
        query = select(Device.id).where(Device.name == name)
        if exclude_id:
            query = query.where(Device.id != exclude_id)

        if await self.db.scalar(query):
            raise AlreadyExistHTTPException(field='name')

    async def get_by_id(self, device_id: int) -> Device:
        """Get device by id."""
        self.logger.info('Getting a Device')
        return await self._get_or_404(device_id)

    async def create(self, device_create: DeviceCreate) -> Device:
        """Create device."""
        self.logger.info('Creating a Device')
        await self._check_name_unique(device_create.name)

        device = Device(**device_create.model_dump())
        self.db.add(device)
        await self.db.commit()
        self.logger.info('Device saved')
        await self.db.refresh(device)
        return device

    async def delete(self, device_id: int) -> None:
        """Delete device."""
        self.logger.info('Deleting a Device')
        device = await self._get_or_404(device_id)
        await self.db.delete(device)
        await self.db.commit()
        self.logger.info('Device deleted')

    async def update(
        self,
        device_id: int,
        device_update: DeviceUpdate,
    ) -> Device:
        """Update device."""
        self.logger.info('Updating a Device')
        device = await self._get_or_404(device_id)

        await self._check_name_unique(device_update.name, device.id)

        update_dict = device_update.model_dump(exclude_unset=True)
        for field, value in update_dict.items():
            setattr(device, field, value)

        await self.db.commit()
        self.logger.info('Device saved')
        await self.db.refresh(device)
        return device

    async def get_all(self) -> list[Device]:
        """Get all devices."""
        result = await self.db.execute(select(Device))
        return result.scalars().all()
