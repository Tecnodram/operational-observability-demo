# Operational Observability Technical Notes

## Purpose

These notes summarize the technical decisions, implementation approach, and operational lessons behind the demo.

## Implementation Summary

The demo uses a containerized distributed application to represent a simple operational workflow. A user submits a decision through a Flask frontend, Redis queues the event, a .NET worker processes it, PostgreSQL persists the state, and a Node.js service renders results.

OpenTelemetry was added to the Flask service to make request-level behavior visible through OTLP HTTP export. Configuration is provided through environment variables so the same code can run locally, in a demo tenant, or in another compatible observability backend without code changes.

## Observability Decisions

- Use explicit OpenTelemetry instrumentation for the Flask service.
- Keep tokens and endpoints outside the codebase.
- Generate synthetic traffic to validate traces and latency behavior.
- Preserve a simple controlled latency in the vote handler to make request timing easy to observe.
- Add a separate operational API to demonstrate applicability beyond the original voting workflow.

## Operational Analytics Angle

The cafeteria demo service models point-of-sale style transaction endpoints:

- `/transactions/sample`
- `/analytics/cash-register`

These endpoints generate service telemetry while keeping the public demo focused on observable operational behavior.

## Lessons Learned

- A useful observability project should show both technical evidence and operational meaning.
- Visibility gaps are a legitimate finding; the engineering value comes from identifying and closing them.
- Public portfolio repositories need security review across code, docs, images, and slide decks.
- Small demos are more credible when they are reproducible, scoped, and honest about tradeoffs.
