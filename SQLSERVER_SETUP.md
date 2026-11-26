# SQL Server setup

This setup runs the Flask application against Microsoft SQL Server using
`pyodbc` and Windows Integrated Authentication. The original MySQL dump remains
available as `student_task_manager.sql`; do not run it in SSMS.

## 1. Install Python dependencies

From the project directory, run:

```powershell
python -m pip install -r requirements.txt
```

The Python environment must have the Microsoft ODBC Driver for SQL Server
installed. This project is configured for `ODBC Driver 18 for SQL Server`.

## 2. Create the database and tasks table

Open `student_task_manager_sqlserver.sql` in SSMS and execute it using a
Windows account allowed to create the `PYPROJECT` database. The script creates
the database and table only if they do not exist; it does not drop existing
objects. It adds the five task rows from the original MySQL dump only when
their IDs are not already present.

## 3. Configure and run the application

The defaults use instance `DESKTOP-TSNG0UB\SQLEXPRESS`, database `PYPROJECT`,
and Windows Integrated Authentication. To override the defaults in PowerShell
for the current terminal session:

```powershell
$env:SQLSERVER_INSTANCE = 'YOUR_INSTANCE_NAME'
$env:SQLSERVER_DATABASE = 'PYPROJECT'
$env:SQLSERVER_TRUST_SERVER_CERTIFICATE = 'yes'
python main.py
```

`SQLSERVER_DRIVER`, `SQLSERVER_ENCRYPT`, and
`SQLSERVER_TRUST_SERVER_CERTIFICATE` can also be set when required by the local
ODBC/server configuration. Certificate validation is enabled by default. The
`yes` setting above is for the confirmed local development instance with an
untrusted certificate; do not use it for production. No SQL username or
password is stored in the application.

Open `http://127.0.0.1:5000` after the server starts. Connection and SQL errors
are surfaced by the application; verify that the SQL Server service is
running, the database exists, and the current Windows account has access if
startup fails.
