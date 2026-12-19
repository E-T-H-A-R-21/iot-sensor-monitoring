
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_db
from app import models, schemas


router = APIRouter(
    prefix="/readings",
    tags=["Readings"]
)


# ==========================================
# 1. Create a New Sensor Reading
# ==========================================

@router.post(
    "/",
    response_model=schemas.ReadingResponse,
    status_code=201
)
def create_reading(
    reading: schemas.ReadingCreate,
    db: Session = Depends(get_db)
):

    # Check if sensor exists
    sensor = db.query(models.Sensor).filter(
        models.Sensor.id == reading.sensor_id
    ).first()

    if sensor is None:
        raise HTTPException(
            status_code=404,
            detail="Sensor not found"
        )

    # Automatically recover inactive sensors
    # Do not change sensors under maintenance
    if sensor.status != "maintenance":
        sensor.status = "active"

    # Create reading object
    new_reading = models.Reading(
        sensor_id=reading.sensor_id,
        temperature=reading.temperature,
        humidity=reading.humidity,
        co2=reading.co2
    )

    try:
        db.add(new_reading)

        # Save reading and sensor status together
        db.commit()

        db.refresh(new_reading)

        return new_reading

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Could not save sensor reading"
        )


# ==========================================
# 2. Get All Sensor Readings
# ==========================================

@router.get(
    "/",
    response_model=list[schemas.ReadingResponse]
)
def get_readings(
    db: Session = Depends(get_db)
):

    readings = db.query(models.Reading).order_by(
        models.Reading.recorded_at.desc()
    ).all()

    return readings


# ==========================================
# 3. Get Recent Readings for Dashboard
# ==========================================

@router.get(
    "/recent",
    response_model=list[schemas.ReadingResponse]
)
def get_recent_readings(
    limit: int = 20,
    db: Session = Depends(get_db)
):

    readings = db.query(models.Reading).order_by(
        models.Reading.recorded_at.desc()
    ).limit(limit).all()

    return readings


# ==========================================
# 4. Get a Specific Reading by ID
# ==========================================

@router.get(
    "/{reading_id}",
    response_model=schemas.ReadingResponse
)
def get_reading(
    reading_id: int,
    db: Session = Depends(get_db)
):

    reading = db.query(models.Reading).filter(
        models.Reading.id == reading_id
    ).first()

    if reading is None:
        raise HTTPException(
            status_code=404,
            detail="Reading not found"
        )

    return reading
