

from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database
def create_database():
    conn = sqlite3.connect("notes.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        note = request.form["note"]

        conn = sqlite3.connect("notes.db")
        conn.execute(
            "INSERT INTO notes (content) VALUES (?)",
            (note,)
        )
        conn.commit()
        conn.close()

        return redirect("/")

    conn = sqlite3.connect("notes.db")
    conn.row_factory = sqlite3.Row

    notes = conn.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template("index.html", notes=notes)


# Delete note
@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):

    conn = sqlite3.connect("notes.db")
    conn.execute("DELETE FROM notes WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    create_database()
    app.run(debug=True)
  
