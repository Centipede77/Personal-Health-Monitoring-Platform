from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.database import Base, engine
from app.services.mqtt_consumer import start_mqtt_consumer
from app.api.telemetry import router as telemetry_router
from app.api.summary import router as summary_router
from app.api.auth import router as auth_router
from app.api.users import router as users_router
from app.api.analytics import router as analytics_router
from app.api.privacy import router as privacy_router
import app.models

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

mqtt_client = None


@app.on_event("startup")
def startup_event():
    global mqtt_client
    Base.metadata.create_all(bind=engine)
    mqtt_client = start_mqtt_consumer()


@app.get("/")
def root():
    return {"message": "Personal Health Monitoring API is running"}


app.include_router(telemetry_router)
app.include_router(summary_router)
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(analytics_router)
app.include_router(privacy_router)