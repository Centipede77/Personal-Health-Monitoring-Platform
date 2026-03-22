# Personal Health Monitoring Platform

## Overview
Personal Health Monitoring Platform is an IoT-based health monitoring system with simulated wearable devices, backend telemetry processing, frontend dashboard, analytics, and privacy/GDPR features.

## Implemented Features
- 3 simulated wearable profiles
- MQTT real-time telemetry
- FastAPI backend
- PostgreSQL storage
- React dashboard
- JWT authentication
- User profile endpoint `/me`
- Analytics:
  - sleep score
  - stress level
  - health insights
- Privacy:
  - data export
  - data erasure

## Technology Stack
- Python
- FastAPI
- PostgreSQL
- Mosquitto MQTT
- React + Vite
- Docker Compose

## Run
### Backend and infrastructure
```bash
docker compose up -d --build
cd frontend
npm install
npm run dev