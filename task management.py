
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database
def create_table():
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)

    # Add completed column to an existing database if needed
    cursor.execute("PRAGMA table_info(tasks)")
    columns = [column[1] for column in cursor.fetchall()]

    if "completed" not in columns:
        cursor.execute(
            "ALTER TABLE tasks ADD COLUMN completed INTEGER DEFAULT 0"
        )

    conn.commit()
    conn.close()


# Display tasks
@app.route("/")
def home():
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    conn.close()

    return render_template("index.html", tasks=tasks)


# Add task
@app.route("/add", methods=["POST"])
def add_task():
    task = request.form["task"]

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (task) VALUES (?)", (task,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Complete task
@app.route("/complete/<int:id>", methods=["POST"])
def complete_task(id):
    completed = 1 if request.form.get("completed") == "1" else 0

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET completed = ? WHERE id = ?",
        (completed, id)
    )

    conn.commit()
    conn.close()

    return redirect("/")

# Edit task
@app.route("/edit/<int:id>", methods=["POST"])
def edit_task(id):
    new_task = request.form["task"]

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET task = ? WHERE id = ?",
        (new_task, id)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Delete task
@app.route("/delete/<int:id>")
def delete_task(id):
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (id,))

    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    create_table()
    app.run(debug=True)
