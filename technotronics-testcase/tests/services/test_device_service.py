import pytest
from unittest.mock import AsyncMock, MagicMock
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.device_service import DeviceService
from app.models import Device
from app.schemas.device_schemas import DeviceCreate, DeviceUpdate
from app.exceptions import (
    NotFoundHTTPException,
    AlreadyExistHTTPException,
)


class TestDeviceService:
    """Tests for DeviceService."""

    @pytest.fixture
    def mock_db(self):
        """Mock database session."""
        return AsyncMock(spec=AsyncSession)

    @pytest.fixture
    def device_service(self, mock_db):
        """DeviceService instance for testing."""
        return DeviceService(mock_db)

    @pytest.fixture
    def sample_device_data(self):
        """Sample device data for creation."""
        return {
            "name": "test_device",
            "firmware_version": "34",
            "is_enabled": True,
        }

    @pytest.fixture
    def mock_device(self):
        """Mock device instance."""
        return Device(
            id=1,
            name="test_device",
        )

    @pytest.mark.asyncio
    async def test_get_or_404_success(
        self,
        device_service,
        mock_db,
        mock_device,
    ):
        """Test successful device retrieval."""
        device_id = 1
        mock_db.get.return_value = mock_device

        result = await device_service._get_or_404(device_id)

        assert result == mock_device
        mock_db.get.assert_called_once_with(Device, device_id)

    @pytest.mark.asyncio
    async def test_get_or_404_not_found(self, device_service, mock_db):
        """Test exception when device not found."""
        device_id = 999
        mock_db.get.return_value = None

        with pytest.raises(NotFoundHTTPException):
            await device_service._get_or_404(device_id)

    @pytest.mark.asyncio
    async def test_check_name_unique_with_exclude_id_and_conflict(
        self,
        device_service,
        mock_db,
    ):
        """Test name uniqueness check when excluded ID record exists."""
        name = "existing_name"
        exclude_id = 1
        mock_db.scalar.return_value = 2

        with pytest.raises(AlreadyExistHTTPException):
            await device_service._check_name_unique(name, exclude_id)

    @pytest.mark.asyncio
    async def test_get_by_id_success(
        self,
        device_service,
        mock_db,
        mock_device,
    ):
        """Test successful device retrieval by ID."""
        device_id = 1
        mock_db.get.return_value = mock_device

        result = await device_service.get_by_id(device_id)

        assert result == mock_device
        mock_db.get.assert_called_once_with(Device, device_id)

    @pytest.mark.asyncio
    async def test_create_success(
        self,
        device_service,
        mock_db,
        sample_device_data,
    ):
        """Test successful device creation."""
        device_create = DeviceCreate(**sample_device_data)
        mock_db.scalar.return_value = None
        mock_db.commit = AsyncMock()
        mock_db.refresh = AsyncMock()

        result = await device_service.create(device_create)

        assert isinstance(result, Device)
        mock_db.add.assert_called_once()
        mock_db.commit.assert_called_once()
        mock_db.refresh.assert_called_once()

    @pytest.mark.asyncio
    async def test_create_name_not_unique(
        self,
        device_service,
        mock_db,
        sample_device_data,
    ):
        """Test device creation with non-unique name."""
        device_create = DeviceCreate(**sample_device_data)
        mock_db.scalar.return_value = 1

        with pytest.raises(AlreadyExistHTTPException):
            await device_service.create(device_create)

    @pytest.mark.asyncio
    async def test_delete_success(self, device_service, mock_db, mock_device):
        """Test successful device deletion."""
        device_id = 1
        mock_db.get.return_value = mock_device
        mock_db.commit = AsyncMock()

        await device_service.delete(device_id)

        mock_db.delete.assert_called_once_with(mock_device)
        mock_db.commit.assert_called_once()

    @pytest.mark.asyncio
    async def test_delete_not_found(self, device_service, mock_db):
        """Test device deletion when device not found."""
        device_id = 999
        mock_db.get.return_value = None

        with pytest.raises(NotFoundHTTPException):
            await device_service.delete(device_id)

    @pytest.mark.asyncio
    async def test_update_success(self, device_service, mock_db, mock_device):
        """Test successful device update."""
        device_id = 1
        update_data = {
            "name": "updated_name",
            "firmware_version": "35",
            "is_enabled": True,
        }
        device_update = DeviceUpdate(**update_data)

        mock_db.get.return_value = mock_device
        mock_db.scalar.return_value = None
        mock_db.commit = AsyncMock()
        mock_db.refresh = AsyncMock()

        result = await device_service.update(device_id, device_update)

        assert result == mock_device
        mock_db.commit.assert_called_once()
        mock_db.refresh.assert_called_once()

    @pytest.mark.asyncio
    async def test_update_device_not_found(self, device_service, mock_db):
        """Test device update when device not found."""
        device_id = 999
        update_data = {
            "name": "updated_name",
            "firmware_version": "35",
            "is_enabled": True,
        }
        device_update = DeviceUpdate(**update_data)

        mock_db.get.return_value = None

        with pytest.raises(NotFoundHTTPException):
            await device_service.update(device_id, device_update)

    @pytest.mark.asyncio
    async def test_get_all_success(self, device_service, mock_db, mock_device):
        """Test successful retrieval of all devices."""
        expected_devices = [mock_device, Device(id=2, name="device2")]
        mock_result = MagicMock()
        mock_result.scalars.return_value.all.return_value = expected_devices
        mock_db.execute.return_value = mock_result

        result = await device_service.get_all()

        assert result == expected_devices
        mock_db.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_all_empty(self, device_service, mock_db):
        """Test retrieval when no devices exist."""
        expected_devices = []
        mock_result = MagicMock()
        mock_result.scalars.return_value.all.return_value = expected_devices
        mock_db.execute.return_value = mock_result

        result = await device_service.get_all()

        assert result == expected_devices
        assert len(result) == 0
