import os
import time
import psycopg2

from flask import Flask, jsonify, request, g

app = Flask(__name__)

# Enable request logging
app.logger.setLevel("INFO")


# Neon database or local Docker database
DATABASE_URL = os.getenv("DATABASE_URL") or (
    "postgresql://"
    + os.getenv("POSTGRES_USER", "devuser")
    + ":"
    + os.getenv("POSTGRES_PASSWORD", "devpassword123")
    + "@db:5432/"
    + os.getenv("POSTGRES_DB", "devdeploy")
)


# Start request timer
@app.before_request
def start_timer():
    g.start_time = time.perf_counter()


# Log every request
@app.after_request
def log_request(response):
    duration = (time.perf_counter() - g.start_time) * 1000

    app.logger.info(
        "%s %s %s %.2f ms",
        request.method,
        request.path,
        response.status_code,
        duration
    )

    return response


# Connect to PostgreSQL
def connect_db():
    for attempt in range(10):
        try:
            return psycopg2.connect(
                DATABASE_URL,
                connect_timeout=5
            )

        except psycopg2.OperationalError:
            app.logger.warning(
                "Database connection attempt %s failed",
                attempt + 1
            )

            if attempt == 9:
                raise

            time.sleep(3)


# Create notes table
def create_table():
    conn = connect_db()
    cur = conn.cursor()

    try:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id SERIAL PRIMARY KEY,
                title VARCHAR(200) NOT NULL
            )
        """)

        conn.commit()

    finally:
        cur.close()
        conn.close()


# Home page
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to DevDeploy - Week 4 Cloud Deployment"
    })


# Database health check
@app.route("/health")
def health():
    conn = None
    cur = None

    try:
        conn = connect_db()
        cur = conn.cursor()
        cur.execute("SELECT 1")

        return jsonify({"status": "ok"}), 200

    except Exception:
        app.logger.exception("Database health check failed")

        return jsonify({
            "status": "error",
            "database": "unavailable"
        }), 503

    finally:
        if cur is not None:
            cur.close()

        if conn is not None:
            conn.close()


# Get all notes
@app.route("/notes", methods=["GET"])
def get_notes():
    conn = connect_db()
    cur = conn.cursor()

    try:
        cur.execute(
            "SELECT id, title FROM notes ORDER BY id"
        )

        rows = cur.fetchall()

        notes = [
            {"id": row[0], "title": row[1]}
            for row in rows
        ]

        return jsonify(notes)

    finally:
        cur.close()
        conn.close()


# Create a new note
@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({
            "error": "Title is required"
        }), 400

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return jsonify({
            "error": "Title is required"
        }), 400

    title = title.strip()

    if len(title) > 200:
        return jsonify({
            "error": "Title must not exceed 200 characters"
        }), 400

    conn = connect_db()
    cur = conn.cursor()

    try:
        cur.execute(
            "INSERT INTO notes (title) VALUES (%s) RETURNING id",
            (title,)
        )

        note_id = cur.fetchone()[0]
        conn.commit()

        return jsonify({
            "id": note_id,
            "title": title
        }), 201

    finally:
        cur.close()
        conn.close()


# Start application
if __name__ == "__main__":
    create_table()

    port = int(os.environ.get("PORT", 8000))

    app.run(
        host="0.0.0.0",
        port=port
    )
