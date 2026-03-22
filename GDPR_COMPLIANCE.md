# GDPR COMPLIANCE

## GDPR Principles

### Lawfulness, Fairness, Transparency
Users can see what data is processed and for what purpose.

### Purpose Limitation
Data is only used for monitoring, analytics, and dashboard features.

### Data Minimization
Only essential account and telemetry data is stored.

### Integrity and Confidentiality
The system protects data using:
- JWT authentication
- authorization
- password hashing
- backend validation

## Rights of the Data Subject

### Right of Access
Implemented through:
- `GET /privacy/export`

### Right to Erasure
Implemented through:
- `DELETE /privacy/erase`

### Right to Data Portability
Implemented through JSON export in:
- `GET /privacy/export`

## Sensitive Data
Health-related telemetry is treated as sensitive personal data.

## Ethical Commitments
- no discrimination by insurers or employers
- no hidden profiling
- analytics are informational only
- the system does not replace medical diagnosis