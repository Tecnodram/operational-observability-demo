# Cafeteria Operational Transaction Demo

## Purpose

The cafeteria demo extends the observability case study beyond the original voting workflow. It models a small operational point-of-sale flow where a business transaction can be observed as service activity, request latency, throughput, and transaction-oriented telemetry.

The goal is to show how an operational workflow such as a sale, charge, or cash-register event can be represented safely as observable service behavior.

## Why It Was Added

The voting application demonstrates a user decision flow. The cafeteria demo adds a more business-oriented operational scenario:

- A sale is completed.
- A cash-register summary is queried.
- Requests produce traceable service activity.
- The service appears independently in the observability backend.
- Traffic can be generated repeatedly to show throughput and response time.

This helps tell a broader portfolio story: observability is not limited to web voting flows; the same approach can be applied to operational systems such as retail, cafeteria, point-of-sale, inventory, or back-office workflows.

## Public-Safe Implementation

The public version uses a lightweight Flask API named `cafeteria-demo-service`.

It exposes:

- `GET /` - service metadata and available routes.
- `GET /health` - health probe.
- `GET /transactions/sample` - sample completed sale event.
- `GET /analytics/cash-register` - sample cash-register operational summary.

The service is instrumented with OpenTelemetry and exports traces through OTLP HTTP using environment variables.

## Repository Boundary

The public repository focuses on source code, documentation, and reproducible observability behavior. Generated binaries, local databases, license state, and machine-specific artifacts are intentionally excluded.

This keeps the project easier to inspect, safer to publish, and focused on the observability pattern.

## How To Run

Start the environment:

```powershell
docker compose up -d --build cafeteria-demo
```

Open:

```text
http://localhost:8090
```

Generate traffic:

```powershell
for ($i=1; $i -le 50; $i++) {
  Invoke-WebRequest http://localhost:8090/transactions/sample | Out-Null
  Invoke-WebRequest http://localhost:8090/analytics/cash-register | Out-Null
  Start-Sleep -Milliseconds 300
}
```

## What To Validate

In the observability backend, review:

- Service detection for `cafeteria-demo-service`.
- Request count and throughput.
- Response time percentiles.
- Distributed traces for transaction and analytics endpoints.
- Whether the operational API can be explained as a business workflow.

## Portfolio Value

This extension demonstrates how observability patterns can be applied to operational transaction systems beyond the initial demo. The point-of-sale workflow is represented as a safe, containerized API that can be instrumented, monitored, and explained as part of a public technical portfolio.
