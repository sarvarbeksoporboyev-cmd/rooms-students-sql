# Architecture

## High level

- `app/cli.py`  
  Command line interface (input parsing, wiring dependencies).

- `app/config.py`  
  DB config from environment variables + optional CLI overrides.

- `app/db/`  
  - `dialects.py`: tiny abstraction for SQL differences (age calculation, upsert syntax, migrations).
  - `database.py`: DB wrapper (connect/execute/fetch) without an ORM.

- `app/services/`  
  - `loader.py`: schema initialization + JSON loading (batch inserts).
  - `queries.py`: required analytical queries (pure SQL).

- `app/exporters/`  
  - `json_exporter.py`, `xml_exporter.py`: formatting output.

## SOLID notes

- **Single Responsibility**: each module does one job (CLI, DB, loading, queries, exporting).
- **Open/Closed**: add new DB dialect by implementing `SqlDialect` methods.
- **Liskov**: `Database` and dialects are used via small protocols/interfaces.
- **Interface Segregation**: `IDatabase` is intentionally small.
- **Dependency Inversion**: services depend on `IDatabase`, not on concrete drivers.

## Extending

- Add a new query: implement a method in `QueryService`, expose it in `run_all()`.
- Add a new output format: create an exporter class implementing `Exporter`.
- Add a DB (e.g., SQLite): create a dialect + connect logic.
