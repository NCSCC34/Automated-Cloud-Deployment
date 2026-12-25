
from flask import Blueprint, render_template, jsonify
import time

from monitor.database import (
    initialize_database,
    get_deployment_history
)

main = Blueprint("main", __name__)

start_time = time.time()

# Initialize database
initialize_database()


@main.route("/")
def home():
    return render_template("index.html")


@main.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@main.route("/health")
def health():
    start = time.perf_counter()

    response = {
        "status": "healthy",
        "application": "CloudOps Scope"
    }

    response_time = round(
        (time.perf_counter() - start) * 1000, 2
    )

    response["response_time_ms"] = response_time

    return jsonify(response), 200


@main.route("/api/status")
def application_status():
    return jsonify({
        "status": "online",
        "uptime_seconds": int(time.time() - start_time)
    })


@main.route("/api/deployment")
def latest_deployment():
    return jsonify({
        "deployment_status": "Not recorded",
        "application": "CloudOps Scope",
        "version": "--",
        "platform": "--",
        "deployment_time": "Not recorded"
    })


@main.route("/api/deployments")
def deployment_history():

    records = get_deployment_history(
        event_type="docker_image_publish"
    )

    return jsonify({
        "total_deployments": len(records),
        "deployments": records
    })
