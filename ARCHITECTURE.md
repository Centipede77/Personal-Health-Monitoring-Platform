# ARCHITECTURE

## System Components

### 1. IoT Layer
A Python simulator emulates wearable devices for three users. Each device sends:
- heart rate
- SpO2
- steps
- HRV
- activity
- sleep stage
- battery level

### 2. Messaging Layer
Telemetry is transmitted through MQTT using Mosquitto broker.

### 3. Backend Layer
FastAPI receives telemetry, stores it in PostgreSQL, and provides REST endpoints for:
- authentication
- telemetry viewing
- summaries
- analytics
- privacy requests

### 4. Frontend Layer
React dashboard displays:
- telemetry table
- analytics results
- current user profile
- login/logout flow

## Data Flow
1. Simulator generates data.
2. MQTT broker receives messages.
3. Backend subscriber consumes messages.
4. Data is stored in PostgreSQL.
5. Frontend fetches data from REST API.

## Security Design
- JWT authentication
- protected `/me` and `/analytics`
- password hashing
- bearer token authorization
- CORS configuration for frontend

## Analytics
- Sleep score from sleep stages
- Stress level from HRV
- Insights from average heart rate, steps, and SpO2

## Privacy by Design
- user authentication required
- export and erase endpoints
- only minimal identity data stored