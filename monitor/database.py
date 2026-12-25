
import sqlite3
from pathlib import Path
from datetime import datetime

DATABASE_PATH = Path(__file__).resolve().parent / "monitoring.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS deployments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                application TEXT NOT NULL,
                version TEXT NOT NULL,
                platform TEXT NOT NULL,
                status TEXT NOT NULL,
                deployment_time TEXT NOT NULL
            )
        """)

        # Add event_type to existing databases safely
        columns = connection.execute(
            "PRAGMA table_info(deployments)"
        ).fetchall()

        column_names = [column["name"] for column in columns]

        if "event_type" not in column_names:
            connection.execute("""
                ALTER TABLE deployments
                ADD COLUMN event_type TEXT NOT NULL DEFAULT 'deployment'
            """)


def record_deployment(
    application,
    version,
    platform,
    status,
    event_type="deployment"
):
    deployment_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    with get_connection() as connection:

        cursor = connection.execute("""
            INSERT INTO deployments
            (
                application,
                version,
                platform,
                status,
                deployment_time,
                event_type
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            application,
            version,
            platform,
            status,
            deployment_time,
            event_type
        ))

        return cursor.lastrowid


def get_deployment_history(event_type=None):

    with get_connection() as connection:

        if event_type:
            records = connection.execute("""
                SELECT * FROM deployments
                WHERE event_type = ?
                ORDER BY id DESC
            """, (event_type,)).fetchall()

        else:
            records = connection.execute("""
                SELECT * FROM deployments
                ORDER BY id DESC
            """).fetchall()

        return [dict(record) for record in records]
