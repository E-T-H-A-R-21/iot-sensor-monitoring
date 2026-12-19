from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import func

from app.database import get_db
from app import models, schemas


router = APIRouter(
    prefix="/sensors",
    tags=["Sensors"]
)


# Sensor failure detection threshold
SENSOR_TIMEOUT_SECONDS = 60

# Allowed sensor statuses
ALLOWED_STATUSES = ["active", "inactive", "maintenance"]


# ==========================================
# 1. Get All Sensors
# ==========================================

@router.get("/", response_model=list[schemas.SensorResponse])
def get_sensors(db: Session = Depends(get_db)):

    sensors = db.query(models.Sensor).order_by(
        models.Sensor.id
    ).all()

    return sensors


# ==========================================
# 2. Create a New Sensor
# ==========================================

@router.post("/", response_model=schemas.SensorResponse, status_code=201)
def create_sensor(
    sensor: schemas.SensorCreate,
    db: Session = Depends(get_db)
):

    existing_sensor = db.query(models.Sensor).filter(
        models.Sensor.sensor_code == sensor.sensor_code
    ).first()

    if existing_sensor:
        raise HTTPException(
            status_code=409,
            detail="Sensor code already exists"
        )

    new_sensor = models.Sensor(
        sensor_code=sensor.sensor_code,
        facility_name=sensor.facility_name,
        room_name=sensor.room_name,
        status=sensor.status
    )

    try:
        db.add(new_sensor)
        db.commit()
        db.refresh(new_sensor)

        return new_sensor

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Could not create sensor"
        )


# ==========================================
# 3. Get a Specific Sensor
# ==========================================

@router.get("/{sensor_id}", response_model=schemas.SensorResponse)
def get_sensor(
    sensor_id: int,
    db: Session = Depends(get_db)
):

    sensor = db.query(models.Sensor).filter(
        models.Sensor.id == sensor_id
    ).first()

    if sensor is None:
        raise HTTPException(
            status_code=404,
            detail="Sensor not found"
        )

    return sensor


# ==========================================
# 4. Manually Update Sensor Status
# ==========================================

@router.patch("/{sensor_id}/status")
def update_sensor_status(
    sensor_id: int,
    status: str,
    db: Session = Depends(get_db)
):

    sensor = db.query(models.Sensor).filter(
        models.Sensor.id == sensor_id
    ).first()

    if sensor is None:
        raise HTTPException(
            status_code=404,
            detail="Sensor not found"
        )

    if status not in ALLOWED_STATUSES:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid status. Allowed values: {ALLOWED_STATUSES}"
        )

    try:
        sensor.status = status

        db.commit()
        db.refresh(sensor)

        return {
            "message": "Sensor status updated successfully",
            "sensor_code": sensor.sensor_code,
            "status": sensor.status
        }

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Could not update sensor status"
        )


# ==========================================
# 5. Automatic Sensor Failure Detection
# ==========================================

def update_sensor_statuses(db: Session):

    current_time = datetime.now(timezone.utc)

    timeout_limit = current_time - timedelta(
        seconds=SENSOR_TIMEOUT_SECONDS
    )

    # Get the latest reading timestamp for each sensor
    latest_readings = db.query(
        models.Reading.sensor_id,
        func.max(models.Reading.recorded_at).label("last_reading")
    ).group_by(
        models.Reading.sensor_id
    ).all()

    latest_reading_map = {
        item.sensor_id: item.last_reading
        for item in latest_readings
    }

    sensors = db.query(models.Sensor).all()

    for sensor in sensors:

        # Preserve maintenance status
        if sensor.status == "maintenance":
            continue

        last_reading = latest_reading_map.get(sensor.id)

        # No readings received
        if last_reading is None:
            sensor.status = "inactive"

        # Last reading exceeded timeout
        elif last_reading < timeout_limit:
            sensor.status = "inactive"

        # Recent readings received
        else:
            sensor.status = "active"

    try:
        db.commit()

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Could not update sensor statuses"
        )


# ==========================================
# 6. Get Sensor Statistics
# ==========================================

@router.get("/stats/overview")
def get_sensor_statistics(db: Session = Depends(get_db)):

    # Automatically detect sensor failures
    update_sensor_statuses(db)

    total_sensors = db.query(models.Sensor).count()

    active_sensors = db.query(models.Sensor).filter(
        models.Sensor.status == "active"
    ).count()

    inactive_sensors = db.query(models.Sensor).filter(
        models.Sensor.status == "inactive"
    ).count()

    maintenance_sensors = db.query(models.Sensor).filter(
        models.Sensor.status == "maintenance"
    ).count()

    return {
        "total_sensors": total_sensors,
        "active_sensors": active_sensors,
        "inactive_sensors": inactive_sensors,
        "maintenance_sensors": maintenance_sensors
    }