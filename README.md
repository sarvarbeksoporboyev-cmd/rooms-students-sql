# Rooms & Students — DB loader + analytical queries (SQL only)

This repository implements the test assignment:

- Relational schema for `rooms` and `students` (many-to-one).
- Load JSON files into a relational DB (PostgreSQL or MySQL).
- Run required aggregate queries **at DB level** (SQL).
- Export results as **JSON** or **XML**.
- Provide **index** statements to optimize those queries.

## Tech

- Python (no ORM)
- DB-API drivers:
  - PostgreSQL: `psycopg` (v3)
  - MySQL: `mysql-connector-python`
- Output: JSON / XML

## Project structure

- `app/cli.py` — CLI entrypoint
- `app/db/` — DB wrapper + SQL dialects
- `app/services/` — loader + query service
- `app/exporters/` — JSON/XML exporters
- `migrations/` — schema + indexes SQL
- `docs/` — understanding/architecture/jira breakdown

## 1) Create virtual environment

### Windows (PowerShell)
```powershell
cd path\to\repo
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, run once:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Windows (cmd.exe)
```bat
cd path\to\repo
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

### macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 2) Prepare database

### PostgreSQL (recommended for local run)

1. Make sure PostgreSQL server is installed and running.
2. Create a database (example `rooms_students`).

In `psql`:
```sql
CREATE DATABASE rooms_students;
```

Or in pgAdmin: create DB via UI.

### MySQL
Create a database:
```sql
CREATE DATABASE rooms_students;
```

## 3) Configure DB connection

Create a `.env` file in project root:

```env
DB_DRIVER=postgres
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=postgres
DB_NAME=rooms_students
```

(You can also pass these values via CLI flags, see below.)

## 4) Run (load + query + export)

Example (uses sample data in `data/`):

```bash
python -m app.cli --rooms data/rooms.json --students data/students.json --format json --output output.json
```

XML output:

```bash
python -m app.cli --rooms data/rooms.json --students data/students.json --format xml --output output.xml
```

Notes:
- By default, the CLI **creates schema**, **creates indexes**, then **loads** JSON data.
- If you want to only run queries on existing data, use `--no-init --no-load`.

## Indexes (SQL)

Index scripts are included:

- PostgreSQL: `migrations/002_indexes_postgres.sql`
- MySQL: `migrations/002_indexes_mysql.sql`

Rationale is described in `docs/indexes.md`.

## Deliverables checklist

- [x] Relational schema (many-to-one)
- [x] Loader script (rooms + students)
- [x] Required SQL queries (DB-level math)
- [x] JSON or XML output
- [x] Query optimization via indexes + SQL
- [x] OOP + SOLID (documented)
- [x] No ORM

## License

MIT (optional; can be removed for a test assignment).
