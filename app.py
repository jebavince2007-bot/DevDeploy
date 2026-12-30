import os
import time
import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)

DATABASE_URL = (
    "postgresql://"
    + os.getenv("POSTGRES_USER", "devuser")
    + ":"
    + os.getenv("POSTGRES_PASSWORD", "devpassword123")
    + "@db:5432/"
    + os.getenv("POSTGRES_DB", "devdeploy")
)


def connect_db():
    for attempt in range(10):
        try:
            return psycopg2.connect(DATABASE_URL)
        except psycopg2.OperationalError:
            print("Waiting for database...")
            time.sleep(3)

    raise Exception("Database connection failed")


def create_table():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id SERIAL PRIMARY KEY,
            title VARCHAR(200) NOT NULL
        )
    """)

    conn.commit()
    cur.close()
    conn.close()


@app.route("/")
def home():
    return jsonify({"message": "Welcome to DevDeploy Project"})


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/notes", methods=["GET"])
def get_notes():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT id, title FROM notes ORDER BY id")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    notes = [{"id": row[0], "title": row[1]} for row in rows]
    return jsonify(notes)


@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()

    if not data or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    conn = connect_db()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO notes (title) VALUES (%s) RETURNING id",
        (data["title"],)
    )

    note_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({
        "id": note_id,
        "title": data["title"]
    }), 201


if __name__ == "__main__":
    create_table()
    app.run(host="0.0.0.0", port=8000)
