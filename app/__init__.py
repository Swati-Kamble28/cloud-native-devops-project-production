import logging
import time

from flask import Flask, g, jsonify, request
from prometheus_client import Counter, Histogram, make_wsgi_app
from werkzeug.middleware.dispatcher import DispatcherMiddleware

logging.basicConfig(
    level=logging.INFO,
    format='{"time": "%(asctime)s", "level": "%(levelname)s", "message": "%(message)s"}'
)
logger = logging.getLogger(__name__)

REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total number of requests",
    ["method", "endpoint", "status"]
)

REQUEST_LATENCY = Histogram(
    "app_request_latency_seconds",
    "Request latency",
    ["endpoint"]
)

def create_app() -> Flask:
    app = Flask(__name__)

    @app.before_request
    def start_timer():
        g.start_time = time.time()

    @app.after_request
    def record_metrics(response):
        endpoint = request.path
        status = str(response.status_code)
        REQUEST_COUNT.labels(request.method, endpoint, status).inc()
        if hasattr(g, "start_time"):
            REQUEST_LATENCY.labels(endpoint).observe(time.time() - g.start_time)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Content-Security-Policy"] = "default-src 'none'"
        return response

    @app.errorhandler(404)
    def not_found(e):
        logger.warning("404 %s %s", request.method, request.path)
        return jsonify({"error": "not found"}), 404

    @app.errorhandler(500)
    def internal_error(e):
        logger.error("500 %s %s: %s", request.method, request.path, e)
        return jsonify({"error": "internal server error"}), 500

    @app.get("/")
    def home():
        return jsonify({
            "message": "Cloud Native DevOps Project is running",
            "status": "success"
        }), 200

    @app.get("/health")
    def health():
        return jsonify({"status": "healthy"}), 200

    @app.get("/ready")
    def ready():
        return jsonify({"status": "ready"}), 200

    @app.get("/api/v1/info")
    def info():
        return jsonify({
            "project": "cloud-native-devops-project",
            "stack": [
                "Flask", "Docker", "GitHub Actions", "Kubernetes",
                "Terraform", "Prometheus", "Grafana"
            ],
            "purpose": "Production-style DevOps portfolio project"
        }), 200

    app.wsgi_app = DispatcherMiddleware(app.wsgi_app, {
        "/metrics": make_wsgi_app()
    })

    return app
