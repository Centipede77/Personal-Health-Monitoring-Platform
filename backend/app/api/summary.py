from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.db.database import get_db
from app.models.health_sample import HealthSample

router = APIRouter(prefix="/summary", tags=["Summary"])


@router.get("/")
def get_summary(db: Session = Depends(get_db)):
    samples = db.query(HealthSample).order_by(desc(HealthSample.timestamp)).limit(50).all()

    if not samples:
        return {
            "avg_heart_rate": 0,
            "avg_spo2": 0,
            "total_steps": 0,
            "avg_hrv": 0,
            "sample_count": 0,
        }

    avg_heart_rate = round(sum(s.heart_rate for s in samples) / len(samples))
    avg_spo2 = round(sum(s.spo2 for s in samples) / len(samples))
    total_steps = sum(s.steps_delta for s in samples)
    avg_hrv = round(sum(s.hrv for s in samples) / len(samples))

    return {
        "avg_heart_rate": avg_heart_rate,
        "avg_spo2": avg_spo2,
        "total_steps": total_steps,
        "avg_hrv": avg_hrv,
        "sample_count": len(samples),
    }