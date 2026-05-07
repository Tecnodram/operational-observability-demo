# Architecture

The demo is intentionally small but distributed enough to show real service boundaries.

```mermaid
flowchart TD
    Browser["Browser"] --> Vote["vote-service<br/>Flask"]
    Vote --> Redis["Redis"]
    Redis --> Worker["worker<br/>.NET"]
    Worker --> DB["PostgreSQL"]
    DB --> Result["result-service<br/>Node.js"]
    Browser --> Cafeteria["cafeteria-demo-service<br/>Flask API"]
    Vote --> Traces["OTLP HTTP traces"]
    Cafeteria --> Traces
```

## Services

- `vote-service`: Flask frontend instrumented with OpenTelemetry.
- `result-service`: Node.js results UI.
- `worker`: .NET background processor.
- `redis`: queue/cache layer.
- `db`: PostgreSQL persistence.
- `cafeteria-demo-service`: safe operational transaction API for the portfolio story.

## Observability Flow

Both Flask-based services export traces over OTLP HTTP. Endpoint and token values are injected at runtime through environment variables.
