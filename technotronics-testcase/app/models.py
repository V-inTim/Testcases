from decimal import Decimal

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import (
    String,
    Boolean,
    Numeric,
    Integer,
    ForeignKey,
)

from app.database import Base


class Device(Base):
    """Device Model."""

    __tablename__ = "devices"

    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    firmware_version: Mapped[str] = mapped_column(String(50), nullable=False)
    is_enabled: Mapped[str] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )

    batteries = relationship("Battery", back_populates="device")


class Battery(Base):
    """Battery Model."""

    __tablename__ = "batteries"

    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    # номинальное напряжение измеряется в вольтах
    nominal_voltage: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
    )
    # остаточная емкость измеряется в ампер-часах
    remaining_capacity: Mapped[Decimal] = mapped_column(
        Numeric(8, 2),
        nullable=False,
    )
    # срок службы измеряется в годах
    service_life: Mapped[int] = mapped_column(Integer, nullable=False)
    device_id: Mapped[int] = mapped_column(ForeignKey("devices.id"))

    device = relationship('Device', back_populates="batteries")
