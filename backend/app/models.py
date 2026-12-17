from sqlalchemy import (
    Column,
    Integer,
    BigInteger,
    String,
    Numeric,
    ForeignKey,
    DateTime,
    text
)
from sqlalchemy.orm import relationship

from app.database import Base


class Sensor(Base):
    __tablename__ = "sensors"

    id = Column(Integer, primary_key=True, index=True)
    sensor_code = Column(String(50), unique=True, nullable=False)
    facility_name = Column(String(100), nullable=False)
    room_name = Column(String(100), nullable=False)
    status = Column(
        String(20),
        nullable=False,
        server_default=text("'active'")
    )
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP")
    )

    # Relationship with readings
    readings = relationship(
        "Reading",
        back_populates="sensor"
    )


class Reading(Base):
    __tablename__ = "readings"

    id = Column(BigInteger, primary_key=True, index=True)

    sensor_id = Column(
        Integer,
        ForeignKey("sensors.id", ondelete="RESTRICT"),
        nullable=False
    )

    temperature = Column(Numeric(6, 2), nullable=False)
    humidity = Column(Numeric(5, 2), nullable=False)
    co2 = Column(Integer, nullable=False)

    recorded_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP")
    )

    # Relationship with sensor
    sensor = relationship(
        "Sensor",
        back_populates="readings"
    )