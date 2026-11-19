# Todo Application using Flask and MariaDB

This repository contains a Flask web application with session-based user authentication and personal todo management. It separates authentication routes, todo routes, database operations, and MariaDB connection setup into different modules.

## Features present in the source

- User registration and login
- Password hashing and verification using Werkzeug
- Session-based authentication with Flask-Session
- Create, list, edit, complete, and delete todo items
- MariaDB database access
- Flask blueprints for authentication and todo routes
- HTML templates for registration, login, and the todo page
- JSON endpoints for todo operations

## Technology

- Python
- Flask
- Flask-Session
- MariaDB Python connector
- MariaDB Server
- HTML templates and browser JavaScript Fetch API

## Project structure

```text
.
├── app.py
├── hello.py
├── requirements.txt
├── routes/
│   ├── authorization.py
│   └── todo.py
├── configuration/
│   ├── mariadb_conn.py
│   ├── users.py
│   └── todo.py
└── templates/
    ├── register.html
    ├── login.html
    └── todo.html
```

## Prerequisites

- Python 3.10 or newer, subject to dependency compatibility
- MariaDB Server
- pip

## Install

```bash
git clone https://github.com/KARTHIKEYAN-GHOST/Todo_Flask_Project.git
cd Todo_Flask_Project

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Database configuration

Create a MariaDB database and tables matching the columns used by `configuration/users.py` and `configuration/todo.py`. The current connection module should be checked for its expected environment variables and database settings before running.

A representative schema based on the SQL statements in the application is:

```sql
CREATE DATABASE FlaskProject;
USE FlaskProject;

CREATE TABLE User (
    User_id INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Email VARCHAR(255) NOT NULL UNIQUE,
    Password VARCHAR(255) NOT NULL
);

CREATE TABLE Todo (
    Unique_id INT AUTO_INCREMENT PRIMARY KEY,
    User_id INT NOT NULL,
    Title VARCHAR(255) NOT NULL,
    Description TEXT,
    Completed TINYINT(1) NOT NULL DEFAULT 0,
    Updated_on DATETIME NULL,
    FOREIGN KEY (User_id) REFERENCES User(User_id)
);
```

Treat this as a starting point, not a migration script: verify the actual SQL queries and existing database schema before creating or changing tables. Configure the database connection and Flask session secret outside source control. Never commit production credentials or a reusable secret key.

## Run

```bash
python app.py
```

The Flask application is configured to serve on port `5000`; open `http://127.0.0.1:5000`.

## Routes

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Redirect to the login page |
| GET, POST | `/register` | Registration page and registration submission |
| GET, POST | `/login` | Login page and authentication |
| GET, POST | `/logout` | Clear the user session |
| GET | `/todo` | Todo page for the authenticated user |
| GET | `/api/todos` | Retrieve the current user's todo records |
| POST | `/add` | Add a todo |
| PUT | `/edit` | Edit a todo |
| PUT | `/update` | Update completion state |
| DELETE | `/delete` | Delete a todo |

The todo API operations use JSON request bodies.

## Security and deployment notes

This is a learning project. Before deployment, verify that all SQL operations are parameterized, enforce ownership checks for every todo operation, configure secure session cookies and CSRF protection for browser forms, validate request payloads, and run behind a production WSGI server. Do not expose Flask debug mode in production.
