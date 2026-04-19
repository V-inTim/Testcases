from decimal import Decimal
from typing import Optional
from datetime import datetime

from pydantic import BaseModel


class BatteryCreate(BaseModel):
    """Battery Create schema."""

    name: str
    nominal_voltage: Decimal
    remaining_capacity: Decimal
    service_life: int
    device_id: Optional[int] = None


class BatteryUpdate(BaseModel):
    """Battery Update schema."""

    name: str
    nominal_voltage: Decimal
    remaining_capacity: Decimal
    service_life: int
    device_id: Optional[int] = None


class Battery(BaseModel):
    """Battery response schema."""

    id: int
    name: str
    nominal_voltage: Decimal
    remaining_capacity: Decimal
    service_life: int
    device_id: Optional[int] = None
    created_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.strftime("%Y-%m-%d %H:%M:%S")
        }
