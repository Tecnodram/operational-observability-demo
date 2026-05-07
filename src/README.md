# Source Layout

The original demo application keeps its service folders at the repository root so Docker Compose remains simple and compatible with the upstream sample structure.

- `vote/`: Flask frontend with OpenTelemetry instrumentation.
- `result/`: Node.js result UI.
- `worker/`: .NET worker.
- `seed-data/`: optional demo data generator.
- `cafeteria-demo/`: safe operational analytics API used for the portfolio extension.
