from flask import Flask, render_template, request, make_response, g
from redis import Redis
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.semconv.resource import ResourceAttributes
import os
import socket
import random
import json
import logging
import time

OTLP_TRACES_PATH = "/v1/traces"


def _parse_otlp_headers(headers_value):
    headers = {}
    for header in headers_value.split(","):
        key, separator, value = header.partition("=")
        if separator:
            headers[key.strip()] = value.strip()
    return headers


def configure_tracing():
    service_name = os.getenv("OTEL_SERVICE_NAME", "vote-service")
    endpoint = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT")
    headers = os.getenv("OTEL_EXPORTER_OTLP_HEADERS", "")
    api_token = os.getenv("DYNATRACE_API_TOKEN")

    resource = Resource.create({
        ResourceAttributes.SERVICE_NAME: service_name,
    })
    provider = TracerProvider(resource=resource)
    exporter_args = {}

    if endpoint:
        exporter_args["endpoint"] = endpoint.rstrip("/") + OTLP_TRACES_PATH
    if headers:
        exporter_args["headers"] = _parse_otlp_headers(headers)
    elif api_token:
        exporter_args["headers"] = {"Authorization": f"Api-Token {api_token}"}

    provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(**exporter_args)))
    trace.set_tracer_provider(provider)


option_a = os.getenv('OPTION_A', "Cats")
option_b = os.getenv('OPTION_B', "Dogs")
hostname = socket.gethostname()

configure_tracing()
app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)

gunicorn_error_logger = logging.getLogger('gunicorn.error')
app.logger.handlers.extend(gunicorn_error_logger.handlers)
app.logger.setLevel(logging.INFO)

def get_redis():
    if not hasattr(g, 'redis'):
        g.redis = Redis(host="redis", db=0, socket_timeout=5)
    return g.redis

@app.route("/", methods=['POST','GET'])
def hello():
    time.sleep(1)
    voter_id = request.cookies.get('voter_id')
    if not voter_id:
        voter_id = hex(random.getrandbits(64))[2:-1]

    vote = None

    if request.method == 'POST':
        redis = get_redis()
        vote = request.form['vote']
        app.logger.info('Received vote for %s', vote)
        data = json.dumps({'voter_id': voter_id, 'vote': vote})
        redis.rpush('votes', data)

    resp = make_response(render_template(
        'index.html',
        option_a=option_a,
        option_b=option_b,
        hostname=hostname,
        vote=vote,
    ))
    resp.set_cookie('voter_id', voter_id)
    return resp


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=80, debug=True, threaded=True)
