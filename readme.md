## Features

- User registration and login
- Session-based authentication
- Create todo items
- View todo items
- Edit todo titles and descriptions
- Mark todo items as completed
- Delete todo items
- MariaDB database integration
- Flask blueprints for separating routes

## Tech Stack

- Python
- Flask
- Flask-Session
- MariaDB
- HTML
- JavaScript Fetch API

## Project Structure

A recommended repository layout is:

flask-todo-app/
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
├── routes/
│   ├── __init__.py
│   ├── authorization.py
│   └── todo.py
├── configuration/
│   ├── mariadb_conn.py
│   ├── users.py
│   └── todo.py
├── templates/
│   ├── login.html
│   ├── register.html
│   └── todo.html
└── service/
    └── todo.py

The uploaded project has these files under `project/`. You can either keep that folder and adjust the commands below, or move the application files to the repository root for a simpler layout.

## Requirements

- Python 3.10 or newer (use a version supported by your installed dependencies)
- MariaDB Server
- `pip`

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

Replace the URL with your GitHub repository URL.

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```bat
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MariaDB

Start MariaDB and create a database:

```sql
CREATE DATABASE FlaskProject;
```

The application expects database tables named `User` and `Todo`. Create those tables to match the columns referenced in the source code.

The source code uses these columns:

- `User`: `User_id`, `Name`, `Email`, `Password`
- `Todo`: `Unique_id`, `User_id`, `Title`, `Description`, `Completed`, `Updated_on`

A possible starting schema is shown below. Review it against your existing database and adjust types or constraints as needed before running it:

```sql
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
    CONSTRAINT fk_todo_user
        FOREIGN KEY (User_id) REFERENCES User(User_id)
        ON DELETE CASCADE
);
```

> Run the SQL in your own development database. If you already have tables, back them up and check their schema before applying changes.

### 5. Set environment variables

Do not commit database passwords or Flask secret keys to GitHub. Configure these values in your terminal or deployment environment:

- `DB_HOST` — database host, typically `localhost` for local development
- `DB_USER` — MariaDB username
- `DB_PASSWORD` — MariaDB password
- `DB_NAME` — database name, for example `FlaskProject`
- `FLASK_SECRET_KEY` — a long, random secret key

Example for macOS / Linux:

```bash
export DB_HOST=localhost
export DB_USER=your_database_user
export DB_PASSWORD='your_database_password'
export DB_NAME=FlaskProject
export FLASK_SECRET_KEY='replace-with-a-long-random-secret'
```

Example for Windows PowerShell:

```powershell
$env:DB_HOST = "localhost"
$env:DB_USER = "your_database_user"
$env:DB_PASSWORD = "your_database_password"
$env:DB_NAME = "FlaskProject"
$env:FLASK_SECRET_KEY = "replace-with-a-long-random-secret"
```

The application code must read these environment variables; setting them alone does not change hardcoded credentials. Never use example credentials in a public or production deployment.

### 6. Run the application

From the directory containing `app.py`:

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

The current development entry point redirects `/` to the login page. Do not run Flask's debug server in production.

## Application Routes

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Redirect to login |
| GET, POST | `/register` | Display registration form / register user |
| GET, POST | `/login` | Display login form / authenticate user |
| GET, POST (current implementation) | `/logout` | Clear the session |
| GET | `/todo` | Display the todo page for a logged-in user |
| GET | `/api/todos` | Retrieve the current user's todo items |
| POST | `/add` | Create a todo item |
| PUT | `/edit` | Edit a todo item |
| PUT | `/update` | Mark a todo item as completed |
| DELETE | `/delete` | Delete a todo item |

The API endpoints expect JSON bodies for todo operations.