from flask import Flask, jsonify
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
import os

OTLP_TRACES_PATH = "/v1/traces"


def _parse_otlp_headers(headers_value):
    headers = {}
    for header in headers_value.split(","):
        key, separator, value = header.partition("=")
        if separator:
            headers[key.strip()] = value.strip()
    return headers


def configure_tracing():
    service_name = os.getenv("OTEL_SERVICE_NAME", "cafeteria-demo-service")
    endpoint = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT")
    headers = os.getenv("OTEL_EXPORTER_OTLP_HEADERS", "")
    api_token = os.getenv("DYNATRACE_API_TOKEN")

    provider = TracerProvider(resource=Resource.create({
        "service.name": service_name,
    }))
    exporter_args = {}

    if endpoint:
        exporter_args["endpoint"] = endpoint.rstrip("/") + OTLP_TRACES_PATH
    if headers:
        exporter_args["headers"] = _parse_otlp_headers(headers)
    elif api_token:
        exporter_args["headers"] = {"Authorization": f"Api-Token {api_token}"}

    provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(**exporter_args)))
    trace.set_tracer_provider(provider)


configure_tracing()
app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)


@app.get("/")
def index():
    return jsonify({
        "service": os.getenv("OTEL_SERVICE_NAME", "cafeteria-demo-service"),
        "domain": "cafeteria-operations",
        "status": "running",
        "health_path": "/health",
        "transactions_path": "/transactions/sample",
        "summary_path": "/analytics/cash-register",
    })


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/transactions/sample")
def sample_transaction():
    return jsonify({
        "transaction_id": "demo-sale-001",
        "channel": "point-of-sale",
        "items": 3,
        "total": 124.50,
        "currency": "MXN",
        "status": "completed",
    })


@app.get("/analytics/cash-register")
def cash_register_summary():
    return jsonify({
        "register": "demo-register-01",
        "open_transactions": 0,
        "completed_transactions": 42,
        "estimated_revenue": 5186.75,
        "currency": "MXN",
    })
