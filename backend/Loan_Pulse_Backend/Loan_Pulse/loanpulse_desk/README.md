# LoanPulse Desk Backend

Enterprise Loan Compliance Platform - REST API Backend

## Overview

LoanPulse Desk is a comprehensive backend system for tracking loan agreements, managing compliance obligations, and maintaining audit trails. Built with Python FastAPI and designed to work with Electron desktop clients.

## Features

- **User Management**: Role-based access control (Admin, Compliance Officer, Analyst, Viewer)
- **Loan Tracking**: Full CRUD for loan agreements with status management
- **Obligation Management**: Track covenants, reporting requirements, ESG obligations, events, and payments
- **Covenant Metrics**: Monitor financial ratios and thresholds
- **Compliance Evidence**: Upload and manage proof of compliance
- **Alert System**: Deadline notifications and scheduling
- **Audit Logging**: Immutable action tracking for compliance
- **Reporting**: Generate compliance summaries and loan reports

## Tech Stack

- **Framework**: FastAPI
- **Database**: SQLite (demo) / PostgreSQL (production-ready)
- **ORM**: SQLAlchemy
- **Authentication**: JWT with python-jose
- **Password Hashing**: bcrypt via passlib

## Quick Start

### 1. Install Dependencies

```bash
cd loanpulse_desk
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your settings
```

### 3. Seed Demo Data

```bash
python seeds/seed_data.py
```

### 4. Run the Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Access API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Demo Credentials

| Role | Email | Password |
|------|-------|----------|
| Admin | admin@loanpulse.com | admin123 |
| Compliance Officer | john@loanpulse.com | password123 |
| Analyst | sarah@loanpulse.com | password123 |

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login and get JWT tokens
- `POST /api/v1/auth/refresh` - Refresh access token
- `GET /api/v1/auth/me` - Get current user

### Loans
- `GET /api/v1/loans` - List loans
- `POST /api/v1/loans` - Create loan
- `GET /api/v1/loans/{id}` - Get loan
- `PUT /api/v1/loans/{id}` - Update loan
- `DELETE /api/v1/loans/{id}` - Delete loan
- `GET /api/v1/loans/{id}/summary` - Get compliance summary

### Obligations
- `GET /api/v1/loans/{loan_id}/obligations` - List obligations
- `POST /api/v1/loans/{loan_id}/obligations` - Create obligation
- `GET /api/v1/obligations/upcoming` - Get upcoming deadlines
- `PUT /api/v1/obligations/{id}/status` - Update compliance status

### Reports
- `GET /api/v1/reports/compliance-summary` - Overall summary
- `GET /api/v1/reports/loan/{id}/compliance` - Loan report

## Project Structure

```
loanpulse_desk/
├── app/
│   ├── main.py              # FastAPI entry point
│   ├── config.py            # Configuration
│   ├── database.py          # Database connection
│   ├── models/              # SQLAlchemy models
│   ├── schemas/             # Pydantic schemas
│   ├── services/            # Business logic
│   ├── routes/              # API endpoints
│   ├── auth/                # JWT authentication
│   └── utils/               # Utilities
├── storage/                 # File storage
├── seeds/                   # Seed data
├── requirements.txt
└── .env
```

## License

Proprietary - LoanPulse Corp
