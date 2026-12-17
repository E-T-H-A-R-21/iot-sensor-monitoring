from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict


class SensorCreate(BaseModel):
    sensor_code: str = Field(..., max_length=50)
    facility_name: str = Field(..., max_length=100)
    room_name: str = Field(..., max_length=100)
    status: str = "active"


class SensorResponse(SensorCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ReadingCreate(BaseModel):
    sensor_id: int = Field(..., gt=0)
    temperature: float = Field(..., ge=-40, le=125)
    humidity: float = Field(..., ge=0, le=100)
    co2: int = Field(..., ge=0, le=100000)


class ReadingResponse(ReadingCreate):
    id: int
    recorded_at: datetime

    model_config = ConfigDict(from_attributes=True)