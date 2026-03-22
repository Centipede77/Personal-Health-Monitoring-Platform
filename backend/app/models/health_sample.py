from sqlalchemy import Column, Integer, String, DateTime
from app.db.database import Base


class HealthSample(Base):
    __tablename__ = "health_samples"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=False)
    device_id = Column(String, index=True, nullable=False)
    timestamp = Column(DateTime, nullable=False)
    heart_rate = Column(Integer, nullable=False)
    spo2 = Column(Integer, nullable=False)
    steps_delta = Column(Integer, nullable=False)
    hrv = Column(Integer, nullable=False)
    activity = Column(String, nullable=False)
    sleep_stage = Column(String, nullable=True)
    battery = Column(Integer, nullable=False)