from typing import Optional
from datetime import datetime

from pydantic import BaseModel


class DeviceCreate(BaseModel):
    """Device Create schema."""

    name: str
    firmware_version: str
    is_enabled: Optional[bool] = None


class DeviceUpdate(BaseModel):
    """Device Create schema."""

    name: str
    firmware_version: str
    is_enabled: bool


class Device(BaseModel):
    """Device response schema."""

    id: int
    name: str
    firmware_version: str
    is_enabled: bool
    created_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.strftime("%Y-%m-%d %H:%M:%S")
        }
