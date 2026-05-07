# Demo Guide

## Start

```powershell
copy .env.example .env
$env:DYNATRACE_OTLP_ENDPOINT="https://your-environment.example.com/api/v2/otlp"
$env:DYNATRACE_API_TOKEN="YOUR_TOKEN_HERE"
docker compose up -d --build
```

## Generate Application Traffic

```powershell
python rum_traffic_simulator.py
```

## Generate Operational API Traffic

The cafeteria demo represents a point-of-sale/cash-register workflow through a safe, containerized operational API.

```powershell
for ($i=1; $i -le 50; $i++) {
  Invoke-WebRequest http://localhost:8090/transactions/sample | Out-Null
  Invoke-WebRequest http://localhost:8090/analytics/cash-register | Out-Null
  Start-Sleep -Milliseconds 300
}
```

## Validate

- Check distributed traces for `vote-service`.
- Check distributed traces for `cafeteria-demo-service`.
- Review request duration, throughput, and endpoint behavior.
- Confirm no real tokens or private URLs are present in the repository.

More context: [../docs/cafeteria_operational_demo.md](../docs/cafeteria_operational_demo.md).
