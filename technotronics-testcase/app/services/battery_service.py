import logging

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func

from app.models import Battery
from app.schemas.battery_schemas import BatteryCreate, BatteryUpdate
from app.exceptions import (
    NotFoundHTTPException,
    AlreadyExistHTTPException,
    BatteryLimitExceededException,
)


BATTERIES_MAX_NUM = 5


class BatteryService:
    """Battery repository."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.logger = logging.getLogger("BatteryService")

    async def _get_or_404(self, battery_id: int) -> Battery:
        """Get battery or raise exception."""
        self.logger.info('Checking the existence of a battery with this id')
        battery = await self.db.get(Battery, battery_id)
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
        query = select(Battery.id).where(Battery.name == name)
        if exclude_id:
            query = query.where(Battery.id != exclude_id)

        if await self.db.scalar(query):
            raise AlreadyExistHTTPException(field='name')

    async def _check_device_capacity(
        self,
        device_id: int,
        exclude_id: int = None,
    ) -> None:
        self.logger.info('Checking the device capacity')
        query = select(func.count(Battery.id)).where(
            Battery.device_id == device_id
        )
        if exclude_id:
            query = query.where(Battery.id != exclude_id)

        if await self.db.scalar(query) >= BATTERIES_MAX_NUM:
            raise BatteryLimitExceededException()

    async def get_by_id(self, battery_id: int) -> Battery:
        """Get battery by id."""
        self.logger.info('Getting a Battery')
        return await self._get_or_404(battery_id)

    async def create(self, battery_create: BatteryCreate) -> Battery:
        """Create battery."""
        self.logger.info('Creating a Battery')
        await self._check_name_unique(battery_create.name)

        battery = Battery(**battery_create.model_dump())
        self.db.add(battery)
        await self.db.commit()
        self.logger.info('Battery saved')
        await self.db.refresh(battery)
        return battery

    async def delete(self, battery_id: int) -> None:
        """Delete battery."""
        self.logger.info('Deleting a Battery')
        battery = await self._get_or_404(battery_id)
        await self.db.delete(battery)
        await self.db.commit()
        self.logger.info('Battery deleted')

    async def update(
        self,
        battery_id: int,
        battery_update: BatteryUpdate,
    ) -> Battery:
        """Update battery."""
        self.logger.info('Updating a Battery')
        battery = await self._get_or_404(battery_id)

        await self._check_name_unique(battery_update.name, battery.id)

        await self._check_device_capacity(battery_update.device_id, battery.id)

        update_dict = battery_update.model_dump(exclude_unset=True)
        for field, value in update_dict.items():
            setattr(battery, field, value)

        await self.db.commit()
        self.logger.info('Update saved')
        await self.db.refresh(battery)
        return battery

    async def get_all(self) -> list[Battery]:
        """Get all batteries."""
        self.logger.info('Getting all batteries')
        result = await self.db.execute(select(Battery))
        return result.scalars().all()
