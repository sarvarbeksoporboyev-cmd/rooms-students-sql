from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Dict

try:
    from dotenv import load_dotenv
except Exception:  # pragma: no cover
    load_dotenv = None  # type: ignore

from app.config import DbConfig
from app.db.database import build_database
from app.exporters.json_exporter import JsonExporter
from app.exporters.xml_exporter import XmlExporter
from app.services.loader import DataLoader
from app.services.queries import QueryService


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="rooms-students",
        description="Load rooms/students JSON into a relational DB and run aggregate queries.",
    )

    p.add_argument("--students", required=True, help="Path to students.json")
    p.add_argument("--rooms", required=True, help="Path to rooms.json")
    p.add_argument("--format", required=True, choices=["json", "xml"], help="Output format")

    # Optional DB overrides (can also be provided via environment variables)
    p.add_argument("--db-driver", choices=["postgres", "mysql"], help="Database driver")
    p.add_argument("--db-host", help="Database host")
    p.add_argument("--db-port", type=int, help="Database port")
    p.add_argument("--db-user", help="Database user")
    p.add_argument("--db-password", help="Database password")
    p.add_argument("--db-name", help="Database name")

    p.add_argument(
        "--no-init",
        action="store_true",
        help="Skip schema creation (tables). Useful if schema already exists.",
    )
    p.add_argument(
        "--no-indexes",
        action="store_true",
        help="Skip creating indexes (recommended to keep enabled).",
    )
    p.add_argument(
        "--no-load",
        action="store_true",
        help="Skip loading JSON data (only run queries).",
    )
    p.add_argument(
        "--output",
        help="Optional output file. If omitted, prints to stdout.",
    )

    return p


def main(argv: list[str] | None = None) -> int:
    if load_dotenv is not None:
        # Loads .env if present (does nothing if absent)
        load_dotenv()

    args = _build_parser().parse_args(argv)

    config = DbConfig.from_env()
    # Apply CLI overrides
    if args.db_driver:
        config = DbConfig(
            driver=args.db_driver,
            host=config.host,
            port=config.port,
            user=config.user,
            password=config.password,
            database=config.database,
        )
    if args.db_host:
        config = DbConfig(driver=config.driver, host=args.db_host, port=config.port, user=config.user, password=config.password, database=config.database)
    if args.db_port:
        config = DbConfig(driver=config.driver, host=config.host, port=args.db_port, user=config.user, password=config.password, database=config.database)
    if args.db_user:
        config = DbConfig(driver=config.driver, host=config.host, port=config.port, user=args.db_user, password=config.password, database=config.database)
    if args.db_password:
        config = DbConfig(driver=config.driver, host=config.host, port=config.port, user=config.user, password=args.db_password, database=config.database)
    if args.db_name:
        config = DbConfig(driver=config.driver, host=config.host, port=config.port, user=config.user, password=config.password, database=args.db_name)

    db = build_database(config)
    loader = DataLoader(db=db)

    if not args.no_init:
        loader.init_schema()
    if not args.no_indexes:
        loader.create_indexes()
    if not args.no_load:
        loader.load_rooms(args.rooms)
        loader.load_students(args.students)

    service = QueryService(db=db)
    payload = service.run_all()

    if args.format == "json":
        out = JsonExporter().export(payload)
    else:
        out = XmlExporter().export(payload)

    if args.output:
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        print(out)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
