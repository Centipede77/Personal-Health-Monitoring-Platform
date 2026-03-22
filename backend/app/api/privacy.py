from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.health_sample import HealthSample

router = APIRouter(prefix="/privacy", tags=["Privacy"])


@router.get("/export")
def export_my_data(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    samples = db.query(HealthSample).filter(HealthSample.user_id == f"u{user.id}").all()

    return {
        "user": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role,
        },
        "health_samples": [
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
        ],
    }


@router.delete("/erase")
def erase_my_data(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    db.query(HealthSample).filter(HealthSample.user_id == f"u{user.id}").delete()
    db.query(User).filter(User.id == user.id).delete()
    db.commit()

    return {"message": "User account and health data erased successfully"}