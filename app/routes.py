
from flask import Blueprint, render_template, jsonify
import time
from datetime import datetime

main = Blueprint("main", __name__)

start_time = time.time()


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
def deployment_history():
    return jsonify({
        "deployment_status": "Successful",
        "application": "CloudOps Scope",
        "version": "1.0.0",
        "platform": "Docker",
        "deployment_time": datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        )
    })
