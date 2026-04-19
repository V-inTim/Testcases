# tests/unit/test_battery_service.py
import pytest
from unittest.mock import AsyncMock, MagicMock
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.battery_service import BatteryService
from app.models import Battery
from app.schemas.battery_schemas import BatteryCreate
from app.exceptions import (
    NotFoundHTTPException,
    AlreadyExistHTTPException,
    BatteryLimitExceededException,
)


class TestBatteryService:
    """Tests for BatteryService."""

    @pytest.fixture
    def mock_db(self):
        """Mock database."""
        return AsyncMock(spec=AsyncSession)

    @pytest.fixture
    def battery_service(self, mock_db):
        """Service instance for testing."""
        return BatteryService(mock_db)

    @pytest.fixture
    def sample_battery_data(self):
        """Example data for creating a battery."""
        return {
            "name": "test_battery",
            "nominal_voltage": 12.5,
            "remaining_capacity": 100.0,
            "service_life": 5,
            "device_id": 1
        }

    @pytest.mark.asyncio
    async def test_get_or_404_success(self, battery_service, mock_db):
        """Test for successful receipt of battery."""
        battery_id = 1
        expected_battery = Battery(id=battery_id, name="test")
        mock_db.get.return_value = expected_battery

        result = await battery_service._get_or_404(battery_id)

        assert result == expected_battery
        mock_db.get.assert_called_once_with(Battery, battery_id)

    @pytest.mark.asyncio
    async def test_get_or_404_not_found(self, battery_service, mock_db):
        """Test NotFoundHTTPException."""
        battery_id = 999
        mock_db.get.return_value = None

        with pytest.raises(NotFoundHTTPException):
            await battery_service._get_or_404(battery_id)

    @pytest.mark.asyncio
    async def test_check_name_unique_success(self, battery_service, mock_db):
        """Test for successful name uniqueness verification."""
        name = "unique_name"
        mock_db.scalar.return_value = None

        await battery_service._check_name_unique(name)

    @pytest.mark.asyncio
    async def test_check_name_unique_with_exclude(
        self,
        battery_service,
        mock_db,
    ):
        """Uniqueness test with ID exclusion."""

        name = "test_name"
        exclude_id = 1
        mock_db.scalar.return_value = None

        await battery_service._check_name_unique(name, exclude_id)

    @pytest.mark.asyncio
    async def test_check_device_capacity_success(
        self,
        battery_service,
        mock_db,
    ):
        """Device Capacity Success Test."""
        device_id = 1
        mock_db.scalar.return_value = 3

        await battery_service._check_device_capacity(device_id)

    @pytest.mark.asyncio
    async def test_check_device_capacity_exceeded(
        self,
        battery_service,
        mock_db,
    ):
        """Battery Limit Exception Test."""

        device_id = 1
        mock_db.scalar.return_value = 5

        with pytest.raises(BatteryLimitExceededException):
            await battery_service._check_device_capacity(device_id)

    @pytest.mark.asyncio
    async def test_create_success(
        self,
        battery_service,
        mock_db,
        sample_battery_data,
    ):
        """Successful Battery Creation Test."""
        battery_create = BatteryCreate(**sample_battery_data)
        mock_db.scalar.return_value = None
        mock_db.commit = AsyncMock()
        mock_db.refresh = AsyncMock()

        result = await battery_service.create(battery_create)

        assert isinstance(result, Battery)
        mock_db.add.assert_called_once()
        mock_db.commit.assert_called_once()
        mock_db.refresh.assert_called_once()

    @pytest.mark.asyncio
    async def test_create_name_not_unique(
        self,
        battery_service,
        mock_db,
        sample_battery_data,
    ):
        """Creation test with non-unique name."""
        battery_create = BatteryCreate(**sample_battery_data)
        mock_db.scalar.return_value = 1

        with pytest.raises(AlreadyExistHTTPException):
            await battery_service.create(battery_create)

    @pytest.mark.asyncio
    async def test_delete_success(self, battery_service, mock_db):
        """Successful battery removal test."""
        battery_id = 1
        existing_battery = Battery(id=battery_id, name="test")
        mock_db.get.return_value = existing_battery
        mock_db.commit = AsyncMock()

        await battery_service.delete(battery_id)

        mock_db.delete.assert_called_once_with(existing_battery)
        mock_db.commit.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_all_success(self, battery_service, mock_db):
        """Test for successful receipt of all batteries."""
        expected_batteries = [
            Battery(id=1, name="battery1"),
            Battery(id=2, name="battery2"),
        ]
        mock_result = MagicMock()
        mock_result.scalars.return_value.all.return_value = expected_batteries
        mock_db.execute.return_value = mock_result

        result = await battery_service.get_all()

        assert result == expected_batteries
        mock_db.execute.assert_called_once()