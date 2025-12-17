from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Literal, Optional


Driver = Literal["postgres", "mysql"]


@dataclass(frozen=True)
class DbConfig:
    driver: Driver
    host: str
    port: int
    user: str
    password: str
    database: str

    @staticmethod
    def from_env(
        *,
        driver_default: Driver = "postgres",
        host_default: str = "localhost",
        port_default_postgres: int = 5432,
        port_default_mysql: int = 3306,
        user_default: str = "postgres",
        password_default: str = "postgres",
        database_default: str = "rooms_students",
    ) -> "DbConfig":
        driver = os.getenv("DB_DRIVER", driver_default).strip().lower()
        if driver not in ("postgres", "mysql"):
            raise ValueError("DB_DRIVER must be 'postgres' or 'mysql'")

        host = os.getenv("DB_HOST", host_default)
        port_str = os.getenv("DB_PORT", "")
        if port_str.strip():
            port = int(port_str)
        else:
            port = port_default_postgres if driver == "postgres" else port_default_mysql

        user = os.getenv("DB_USER", user_default)
        password = os.getenv("DB_PASSWORD", password_default)
        database = os.getenv("DB_NAME", database_default)

        return DbConfig(
            driver=driver, host=host, port=port, user=user, password=password, database=database
        )
