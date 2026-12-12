
from flask import Flask, render_template, request, jsonify
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

app = Flask(__name__)

DB_PATH = Path(__file__).parent / "notes.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


# Save note API
@app.route("/notes", methods=["POST"])
def save_note():

    data = request.get_json(silent=True) or {}
    text = data.get("text", "")

    if not isinstance(text, str) or not text.strip():
        return jsonify({
            "error": "Note cannot be empty!"
        }), 400

    conn = get_db()

    conn.execute(
        "INSERT INTO notes (text, created_at) VALUES (?, ?)",
        (text.strip(), datetime.now(timezone.utc).isoformat())
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Note saved successfully!"
    }), 201


# Get all notes API
@app.route("/notes", methods=["GET"])
def get_notes():

    conn = get_db()

    notes = conn.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return jsonify([
        {
            "id": note["id"],
            "text": note["text"],
            "created_at": note["created_at"]
        }
        for note in notes
    ])


init_db()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
    
