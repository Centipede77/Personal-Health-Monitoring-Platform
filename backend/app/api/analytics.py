from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.db.database import get_db
from app.models.health_sample import HealthSample
from app.api.deps import get_current_user
from app.models.user import User
from app.services.analytics import (
    calculate_sleep_score,
    calculate_stress_level,
    generate_insights,
)

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/")
def get_analytics(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    samples = (
        db.query(HealthSample)
        .filter(HealthSample.user_id == f"u{user.id}")
        .order_by(desc(HealthSample.timestamp))
        .limit(100)
        .all()
    )

    return {
        "sleep_score": calculate_sleep_score(samples),
        "stress_level": calculate_stress_level(samples),
        "insights": generate_insights(samples),
    }