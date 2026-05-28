from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT,
        status TEXT,
        reminder TEXT,
        priority TEXT
    )
    """)

    conn.commit()
    conn.close()

@app.route('/')
def home():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM tasks")
    total = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*) FROM tasks
    WHERE status='Completed'
    """)

    completed = cursor.fetchone()[0]

    progress = 0

    if total > 0:
        progress = int((completed / total) * 100)

    conn.close()

    return render_template(
        'index.html',
        tasks=tasks,
        progress=progress
    )

@app.route('/add', methods=['POST'])
def add_task():

    task = request.form['task']
    reminder = request.form['reminder']
    priority = request.form['priority']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO tasks(task, status, reminder, priority)
    VALUES(?, ?, ?, ?)
    """, (task, "Pending", reminder, priority))

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/delete/<int:id>')
def delete_task(id):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/complete/<int:id>')
def complete_task(id):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE tasks
    SET status='Completed'
    WHERE id=?
    """, (id,))

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/edit/<int:id>')
def edit_page(id):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id=?", (id,))
    task = cursor.fetchone()

    conn.close()

    return render_template('edit.html', task=task)

@app.route('/update/<int:id>', methods=['POST'])
def update_task(id):

    updated_task = request.form['task']
    updated_reminder = request.form['reminder']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE tasks
    SET task=?, reminder=?
    WHERE id=?
    """, (updated_task, updated_reminder, id))

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/completed')
def completed_tasks():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM tasks
    WHERE status='Completed'
    """)

    tasks = cursor.fetchall()

    conn.close()

    return render_template('completed.html', tasks=tasks)

@app.route('/remaining')
def remaining_tasks():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM tasks
    WHERE status='Pending'
    """)

    tasks = cursor.fetchall()

    conn.close()

    return render_template('remaining.html', tasks=tasks)

if __name__ == '__main__':

    init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)