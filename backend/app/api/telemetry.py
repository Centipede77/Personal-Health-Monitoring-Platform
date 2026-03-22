from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.db.database import get_db
from app.models.health_sample import HealthSample

router = APIRouter(prefix="/telemetry", tags=["Telemetry"])


@router.get("/")
def get_samples(db: Session = Depends(get_db)):
    samples = db.query(HealthSample).order_by(desc(HealthSample.timestamp)).limit(50).all()
    return [
        {
            "id": s.id,
            "user_id": s.user_id,
            "device_id": s.device_id,
            "timestamp": s.timestamp,
            "heart_rate": s.heart_rate,
            "spo2": s.spo2,
            "steps_delta": s.steps_delta,
            "hrv": s.hrv,
            "activity": s.activity,
            "sleep_stage": s.sleep_stage,
            "battery": s.battery,
        }
        for s in samples
    ]