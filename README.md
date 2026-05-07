# Operational Observability Demo

**From visibility gaps to actionable operational intelligence.**

This project demonstrates how a small operational system can be instrumented, observed, and explained through a modern observability workflow. It uses a distributed Docker application, explicit OpenTelemetry instrumentation, synthetic traffic, RUM concepts, and an operational transaction demo inspired by point-of-sale/cafeteria workflows.

## Overview

The project starts from a common engineering situation: a distributed application is running, but the operational story is incomplete. Containers respond, users interact with the frontend, and background workers process events, yet the team still needs trace-level visibility, request timing, service boundaries, and a clearer path from symptoms to decisions.

This demo closes that gap by adding OpenTelemetry tracing to the Flask vote service and by exposing a second operational API that represents cafeteria-style transactional activity. The result is a compact case study in observability-driven troubleshooting and operational analytics.

## Why This Project Matters

Operational systems fail in ways that are difficult to explain from logs alone. Teams need to know which service handled a request, how long each interaction took, whether traffic patterns changed, and where user-facing issues appear.

This project highlights:

- Visibility gap detection in a containerized environment.
- Explicit OpenTelemetry instrumentation when automatic discovery is not enough.
- Distributed tracing for request-level troubleshooting.
- Synthetic traffic generation for repeatable validation.
- RUM concepts for user journey analysis.
- Technical storytelling for both engineering and business stakeholders.

## Architecture

```mermaid
flowchart LR
    User["User / Browser"] --> Vote["vote-service<br/>Flask + OpenTelemetry"]
    Vote --> Redis["Redis<br/>queue/cache"]
    Redis --> Worker["worker<br/>.NET processor"]
    Worker --> Postgres["PostgreSQL<br/>results store"]
    Postgres --> Result["result-service<br/>Node.js UI"]
    User --> Cafeteria["cafeteria-demo-service<br/>Operational transaction API"]
    Vote --> OTLP["OTLP HTTP Export"]
    Cafeteria --> OTLP
    OTLP --> Backend["Observability Backend<br/>traces, services, request analytics"]
```

## What Was Implemented

- Docker Compose environment with Python, Node.js, .NET, Redis, and PostgreSQL services.
- Minimal OpenTelemetry tracing in the Flask `vote` service.
- OTLP HTTP export configured through environment variables.
- A `cafeteria-demo-service` API that models operational transactions without relying on generated local artifacts.
- Synthetic traffic generation to produce repeatable traces and request activity.
- Documentation and security notes for a clean public review experience.

The cafeteria operational extension is documented in [docs/cafeteria_operational_demo.md](docs/cafeteria_operational_demo.md).

## Observability Capabilities

- Service detection through explicit `OTEL_SERVICE_NAME` values.
- Distributed traces for `GET /`, `POST /`, and cafeteria transaction endpoints.
- Request rate and latency analysis under generated traffic.
- Troubleshooting narrative around visibility gaps and instrumentation decisions.
- Operational analytics endpoints for transaction and cash-register style summaries.

## Screenshots

Curated screenshots are stored in [docs/screenshots](docs/screenshots). The selected images focus on the technical outcome: local execution, trace visibility, service detection, user-session concepts, and operational transaction monitoring.

Recommended public sequence:

1. App running locally.
2. Docker environment running.
3. OpenTelemetry instrumentation.
4. Synthetic traffic generation.
5. Distributed traces observed.
6. Service detected.
7. RUM/user-session concept.
8. Operational transaction service observed.

## Technologies Used

- Docker and Docker Compose
- Python and Flask
- OpenTelemetry API, SDK, Flask instrumentation, and OTLP HTTP exporter
- Node.js
- .NET worker service
- Redis
- PostgreSQL
- Synthetic traffic generation with Python
- Dynatrace-compatible OTLP ingestion concepts

## Running The Demo

Create a local `.env` file from the safe template:

```powershell
copy .env.example .env
```

Set your own endpoint and token locally:

```powershell
$env:DYNATRACE_OTLP_ENDPOINT="https://your-environment.example.com/api/v2/otlp"
$env:DYNATRACE_API_TOKEN="YOUR_TOKEN_HERE"
docker compose up -d --build
```

Generate traffic:

```powershell
python rum_traffic_simulator.py
```

Generate cafeteria transaction traffic:

```powershell
for ($i=1; $i -le 50; $i++) {
  Invoke-WebRequest http://localhost:8090/transactions/sample | Out-Null
  Invoke-WebRequest http://localhost:8090/analytics/cash-register | Out-Null
  Start-Sleep -Milliseconds 300
}
```

Local URLs:

- Vote frontend: http://localhost:8080
- Results UI: http://localhost:8081
- Cafeteria operational API: http://localhost:8090

## Lessons Learned

- Observability is most useful when it connects technical signals to operational decisions.
- Automatic discovery can be incomplete in local or hybrid environments; explicit instrumentation gives teams control.
- Environment-based configuration is essential for safe, portable demos.
- Screenshots and presentations need the same security review as code.
- A strong portfolio project should explain the engineering decision, the operational impact, and the validation method.

## Security And Privacy Notes

This project uses placeholders for observability endpoints and tokens. Runtime credentials belong in a local `.env` file and should stay outside version control. See [SECURITY.md](SECURITY.md) for the publishing checklist.

## Disclaimer

This is an independent educational and portfolio project. It is not affiliated with or sponsored by Dynatrace. Technology names are used only to describe interoperability and learning context. See [DISCLAIMER.md](DISCLAIMER.md).
