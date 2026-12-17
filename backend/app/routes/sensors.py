from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_db
from app import models, schemas


router = APIRouter(
    prefix="/sensors",
    tags=["Sensors"]
)


# Get all sensors
@router.get("/", response_model=list[schemas.SensorResponse])
def get_sensors(db: Session = Depends(get_db)):
    sensors = db.query(models.Sensor).order_by(
        models.Sensor.id
    ).all()

    return sensors


# Create a new sensor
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


# Get a specific sensor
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
# Get sensor statistics
@router.get("/stats/overview")
def get_sensor_statistics(db: Session = Depends(get_db)):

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