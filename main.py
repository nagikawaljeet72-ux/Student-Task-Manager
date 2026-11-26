import os
from datetime import date

import pyodbc
from flask import Flask, redirect, render_template, request

app = Flask(__name__)

sql_server = os.environ.get("SQLSERVER_INSTANCE", r"DESKTOP-TSNG0UB\SQLEXPRESS")
sql_database = os.environ.get("SQLSERVER_DATABASE", "PYPROJECT")
sql_driver = os.environ.get("SQLSERVER_DRIVER", "ODBC Driver 18 for SQL Server")

connection_string = (
    f"DRIVER={{{sql_driver}}};"
    f"SERVER={sql_server};"
    f"DATABASE={sql_database};"
    "Trusted_Connection=yes;"
    f"Encrypt={os.environ.get('SQLSERVER_ENCRYPT', 'yes')};"
    f"TrustServerCertificate={os.environ.get('SQLSERVER_TRUST_SERVER_CERTIFICATE', 'no')};"
)
db = pyodbc.connect(connection_string)
cursor = db.cursor()


def fetch_tasks():
    columns = [column[0] for column in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


@app.route('/')
def index():
    cursor.execute(
        "SELECT id, title, description, deadline, priority, status "
        "FROM dbo.tasks ORDER BY deadline"
    )
    tasks = fetch_tasks()
    today = date.today()
    for t in tasks:
        if (t['status'] or '').lower() != 'completed':
            if t['deadline'] and t['deadline'] < today:
                t['remark'] = "Overdue"
            elif t['deadline'] == today:
                t['remark'] = "Due Today"
            else:
                t['remark'] = ""
        else:
            t['remark'] = "Done"
    return render_template('index.html', tasks=tasks)


@app.route('/add', methods=['POST'])
def add_task():
    title = request.form['title']
    desc = request.form['description']
    deadline = request.form.get('deadline') or None
    priority = request.form['priority']
    cursor.execute(
        "INSERT INTO dbo.tasks (title, description, deadline, priority, status) "
        "VALUES (?, ?, ?, ?, ?)",
        (title, desc, deadline, priority, 'Pending'),
    )
    db.commit()
    return redirect('/')


@app.route('/update/<int:id>')
def update_status(id):
    cursor.execute("UPDATE dbo.tasks SET status='Completed' WHERE id=?", (id,))
    db.commit()
    return redirect('/')


@app.route('/delete/<int:id>')
def delete_task(id):
    cursor.execute("DELETE FROM dbo.tasks WHERE id=?", (id,))
    db.commit()
    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True)