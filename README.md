# Sentinel

**Application Performance Monitoring and Observability Platform**

Sentinel is a full-stack observability platform designed to help developers monitor application health, investigate system behavior, and identify operational issues through centralized logs, metrics, distributed traces, alerts, and incident management.

It combines a Python backend, a Next.js dashboard, and a Python SDK to provide an integrated monitoring experience.

---

## Screenshots

### Dashboard
![Sentinel Dashboard](screenshots/dashboard.png)

### Logs
![Logs](screenshots/logs.png)

### Metrics
![Metrics](screenshots/metrics.png)

### Traces
![Traces](screenshots/traces.png)

### Alerts
![Alerts](screenshots/alerts.png)

### Incidents
![Incidents](screenshots/incidents.png)

---

## Features

### Observability

- **Logs:** Collect and inspect application logs in a centralized interface.
- **Metrics:** Monitor application metrics and visualize metric time series.
- **Traces:** Capture and inspect trace data to understand application execution.
- **Dashboard:** View application monitoring information through a unified dashboard.

### Alerting and Incident Management

- **Alert Rules:** Configure rules to identify conditions requiring attention.
- **Alerts:** View and manage triggered alerts.
- **Incidents:** Track operational incidents and their resolution status.

### Authentication and API Keys

- User registration and authentication using JWT.
- Project-based API key management.
- API key validation for telemetry ingestion.

### Python SDK

Sentinel includes a Python SDK that allows applications to integrate with the platform and send telemetry data.

---

## Architecture

Sentinel uses a modular architecture consisting of three primary components.

| Component | Technology | Responsibility |
|---|---|---|
| Frontend | Next.js, React, TypeScript | Dashboard and user interface |
| Backend | FastAPI, Python | API, authentication, telemetry and application logic |
| Primary Database | PostgreSQL | Users, projects, API keys, alerts and incidents |
| Analytics Database | ClickHouse | Logs, metrics and traces |
| Cache / Messaging | Redis | Supporting backend infrastructure |
| SDK | Python | Application instrumentation and telemetry integration |

### Data Flow

1. Applications integrate with the Sentinel Python SDK.
2. The SDK sends telemetry data to the backend.
3. The backend validates incoming requests and processes telemetry.
4. Telemetry data is stored in ClickHouse.
5. Application and operational records are stored in PostgreSQL.
6. The frontend retrieves and displays monitoring information through the backend API.

---

## Technology Stack

**Frontend**
- Next.js
- React
- TypeScript
- CSS Modules
- Recharts
- Axios

**Backend**
- Python
- FastAPI
- SQLAlchemy
- Pydantic
- JWT Authentication
- Alembic

**Infrastructure**
- PostgreSQL
- ClickHouse
- Redis
- Docker
- Docker Compose

**SDK**
- Python

---

## Project Structure

```text
Sentinel/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── database/
│   │   ├── models/
│   │   └── schemas/
│   ├── migrations/
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── app/
│   ├── features/
│   ├── lib/
│   └── package.json
│
├── python-sdk/
│   ├── sentinel_sdk/
│   ├── pyproject.toml
│   └── test_sdk.py
│
├── screenshots/
│
├── compose.yaml
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.13
- Node.js and npm
- Docker Desktop
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/ShaikTaha27/Sentinel.git
cd Sentinel
```

### 2. Configure Environment Variables

Create the required environment files:

- `.env` in the project root.
- `backend/.env` in the backend directory.

Configure the database credentials and application secrets in these files. Refer to the application configuration for the required variable names.

Never commit actual environment files or credentials.

### 3. Start Backend Infrastructure

```bash
docker compose up --build -d
```

This starts the backend and its supporting services.

### 4. Start the Frontend

```bash
cd frontend
npm install
npm run dev
```

Open the frontend at:

```text
http://localhost:3000
```

---

## API Documentation

FastAPI provides interactive API documentation when the backend is running.

- Swagger UI: `/docs`
- ReDoc: `/redoc`

---

## Purpose

Sentinel was built to explore the engineering challenges involved in developing an observability platform, including telemetry ingestion, data storage, authentication, API design, monitoring interfaces, alerting, and incident management.

The project brings together backend engineering, frontend development, database design, and application instrumentation in one system.

---

## License

This project is available under the repository's applicable licensing terms.
