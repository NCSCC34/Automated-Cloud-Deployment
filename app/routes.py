from flask import Blueprint, render_template, jsonify
import time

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
    return jsonify({
        "status": "healthy",
        "application": "Cloud DevOps Project"
    }), 200


@main.route("/api/status")
def application_status():
    return jsonify({
        "status": "online",
        "uptime_seconds": int(time.time() - start_time)
    })