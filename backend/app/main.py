from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app import models
from app.database import engine
from app.routes import readings
from app.routes import sensors
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="IoT Sensor Monitoring API",
    description="API for monitoring temperature, humidity, and CO2 readings.",
    version="1.0.0",
    swagger_ui_parameters={
        "syntaxHighlight": False
    }
)
app.include_router(sensors.router)
app.include_router(readings.router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
def root():
    return {
        "message": "Welcome to IoT Sensor Monitoring API",
        "status": "running"
    }


# Application health check
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "IoT Sensor Monitoring API"
    }


# Database health check
@app.get("/health/database")
def database_health_check():

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "database": "disconnected"
            }
        )