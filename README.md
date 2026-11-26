# Student Task Management System

A Flask-based web application for organizing student tasks, deadlines, priorities, and completion status. This is an existing Student Task Manager project that has been modified to use Microsoft SQL Server in place of its original MySQL database.

> **Project attribution:** The original project and its authors are acknowledged. This version documents a database migration and does not claim original authorship of the application.

## Project Overview

The application provides a simple browser-based interface for managing academic tasks. Flask renders the task list with a Jinja template, while Microsoft SQL Server stores task information. The interface uses Bootstrap for its responsive layout.

## Project Objectives

- Provide a straightforward way to record and review student tasks.
- Store task titles, descriptions, deadlines, priorities, and statuses.
- Highlight tasks that are overdue, due today, or completed.
- Demonstrate a Flask application connected to Microsoft SQL Server using `pyodbc`.

## Key Features

- Add a task with a title, optional description and deadline, and priority.
- View tasks ordered by deadline.
- Mark a task as completed.
- Delete a task.
- Display deadline and completion remarks with corresponding table styles.

## Technologies Used

- Python
- Flask and Jinja
- Microsoft SQL Server
- `pyodbc`
- HTML and CSS
- Bootstrap 5.3

## Project Folder Structure

```text
Student-Task-Manager-main/
├── main.py                              # Flask application and SQL Server access
├── main_backup.py                       # Backup of the original application file
├── requirements.txt                     # Python package dependencies
├── student_task_manager_sqlserver.sql   # SQL Server database/table setup
├── student_task_manager.sql             # Original MySQL dump; not for SSMS
├── SQLSERVER_SETUP.md                   # Additional SQL Server setup notes
├── pyproject_StudentTaskManager.docx    # Original project report
├── pyproject_StudentTaskManager.pdf     # Original project report
├── templates/
│   └── index.html                       # Flask/Jinja task page
├── docs/
│   ├── index.html                       # Static project page
│   ├── app.png                          # Application screenshot
│   ├── add.png                          # Add-task screenshot
│   ├── done.png                         # Completed-task screenshot
│   ├── del.png                           # Delete-task screenshot
│   ├── pyproject_StudentTaskManager.docx # Original project report
│   └── pyproject_StudentTaskManager.pdf  # Original project report
├── app.png                              # Application image
└── README.md
```

No separate application CSS file is present; the task page uses Bootstrap classes in the HTML template.

## Database Information

The application connects to Microsoft SQL Server and reads and writes to `dbo.tasks` in the configured database (default: `PYPROJECT`). The table contains an ID, title, description, deadline, priority, and status.

The original MySQL dump, `student_task_manager.sql`, is retained for reference. **Do not run that MySQL dump in SQL Server Management Studio (SSMS).** Use `student_task_manager_sqlserver.sql` for SQL Server setup. It creates the database and table only if they do not already exist and contains conditional inserts for the original sample tasks. Review the script before running it, especially if you do not want those sample rows.

## SQL Server Configuration Instructions

The application uses Windows Integrated Authentication and the Microsoft ODBC Driver 18 for SQL Server by default. Install the Microsoft ODBC Driver separately if it is not already installed.

1. Start the SQL Server instance and confirm that your Windows account can access the target database.
2. If the `PYPROJECT` database or `dbo.tasks` table does not exist, open `student_task_manager_sqlserver.sql` in SSMS and execute it with an account that has permission to create the database. Do not run it if you do not want the optional sample rows.
3. Configure the connection in the PowerShell terminal from which you will run Flask:

   ```powershell
   $env:SQLSERVER_INSTANCE = 'YOUR_SERVER\YOUR_INSTANCE'
   $env:SQLSERVER_DATABASE = 'PYPROJECT'
   ```

   Replace `YOUR_SERVER\YOUR_INSTANCE` with the server and instance name shown in SSMS. `SQLSERVER_DRIVER` can be set if your installed driver has a different name.

The connection encrypts traffic by default and validates the server certificate. For the local development SQL Server instance whose certificate is not trusted by Windows, the application was tested with this additional setting:

```powershell
$env:SQLSERVER_TRUST_SERVER_CERTIFICATE = 'yes'
```

Use that setting only for a trusted local development environment. For production, configure a certificate trusted by the client and leave certificate validation enabled. No database password is required or stored by this Windows-authenticated configuration.

## Python Package Installation

Open PowerShell in the project directory and install the listed Python dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Steps to Run the Application

In the same PowerShell window:

```powershell
cd 'C:\path\to\Student-Task-Manager-main'
$env:SQLSERVER_INSTANCE = 'YOUR_SERVER\YOUR_INSTANCE'
$env:SQLSERVER_DATABASE = 'PYPROJECT'
$env:SQLSERVER_TRUST_SERVER_CERTIFICATE = 'yes'  # Local development only, if needed
python main.py
```

Replace the example directory and SQL Server instance with your actual values. Omit the certificate-trust setting when the server certificate is trusted. The SQL Server service and target database must be available before starting the application.

## Access the Application

When Flask starts successfully, open the following address in a browser:

<http://127.0.0.1:5000>

## Screenshots

The images below are the screenshots already included with the project. Replace them with updated screenshots if the interface changes.

### Application

![Student Task Manager application](docs/app.png)

### Adding a task

![Adding a task](docs/add.png)

### Marking a task as completed

![Completed task](docs/done.png)

### Deleting a task

![Deleting a task](docs/del.png)

## Future Enhancements

The following are possible future improvements and are not implemented in the current application:

- Add task search, filtering, and sorting controls.
- Add student accounts and authentication.
- Add task analytics and charts.
- Improve task validation and feedback messages.

## Modified By

**Kawaljeet Kaur Nagi**

## Acknowledgement

This project is based on the existing Student Task Manager application and acknowledges its original authors and contributors. The current modification replaces the original MySQL connection with Microsoft SQL Server access using `pyodbc`; it does not claim that the existing application was originally developed by the modifier.
