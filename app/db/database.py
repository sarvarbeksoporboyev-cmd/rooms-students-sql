from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable, List, Mapping, Optional, Protocol, Sequence, Tuple

from app.config import DbConfig
from app.db.dialects import MySqlDialect, PostgresDialect, SqlDialect


class DatabaseError(RuntimeError):
    pass


class IDatabase(Protocol):
    dialect: SqlDialect

    def execute_script(self, sql_script: str) -> None: ...
    def executemany(self, sql: str, params: Sequence[Sequence[Any]]) -> None: ...
    def fetch_all(self, sql: str, params: Optional[Sequence[Any]] = None) -> List[Mapping[str, Any]]: ...


def _split_sql_script(sql_script: str) -> List[str]:
    # Very small, safe-enough splitter for our migration scripts.
    # It ignores empty statements and strips whitespace.
    stmts: List[str] = []
    buff: List[str] = []
    for line in sql_script.splitlines():
        stripped = line.strip()
        if stripped.startswith("--") or stripped == "":
            continue
        buff.append(line)
        if stripped.endswith(";"):
            stmt = "\n".join(buff).strip().rstrip(";").strip()
            if stmt:
                stmts.append(stmt)
            buff = []
    # flush remainder
    tail = "\n".join(buff).strip().rstrip(";").strip()
    if tail:
        stmts.append(tail)
    return stmts


@dataclass(frozen=True)
class Database(IDatabase):
    config: DbConfig
    dialect: SqlDialect

    def _connect(self):
        if self.config.driver == "postgres":
            try:
                import psycopg
            except Exception as e:  # pragma: no cover
                raise DatabaseError(
                    "psycopg is required for Postgres. Install with: pip install 'psycopg[binary]'"
                ) from e

            conn = psycopg.connect(
                host=self.config.host,
                port=self.config.port,
                user=self.config.user,
                password=self.config.password,
                dbname=self.config.database,
            )
            return conn

        if self.config.driver == "mysql":
            try:
                import mysql.connector
            except Exception as e:  # pragma: no cover
                raise DatabaseError(
                    "mysql-connector-python is required for MySQL. Install with: pip install mysql-connector-python"
                ) from e

            conn = mysql.connector.connect(
                host=self.config.host,
                port=self.config.port,
                user=self.config.user,
                password=self.config.password,
                database=self.config.database,
                autocommit=False,
            )
            return conn

        raise DatabaseError(f"Unsupported driver: {self.config.driver}")

    def execute_script(self, sql_script: str) -> None:
        stmts = _split_sql_script(sql_script)
        if not stmts:
            return

        conn = self._connect()
        try:
            cur = conn.cursor()
            try:
                for stmt in stmts:
                    cur.execute(stmt)
                conn.commit()
            finally:
                cur.close()
        except Exception as e:
            try:
                conn.rollback()
            except Exception:
                pass
            raise DatabaseError(str(e)) from e
        finally:
            conn.close()

    def executemany(self, sql: str, params: Sequence[Sequence[Any]]) -> None:
        if not params:
            return
        conn = self._connect()
        try:
            cur = conn.cursor()
            try:
                cur.executemany(sql, params)
                conn.commit()
            finally:
                cur.close()
        except Exception as e:
            try:
                conn.rollback()
            except Exception:
                pass
            raise DatabaseError(str(e)) from e
        finally:
            conn.close()

    def fetch_all(self, sql: str, params: Optional[Sequence[Any]] = None) -> List[Mapping[str, Any]]:
        conn = self._connect()
        try:
            # For mysql-connector, dictionary=True gives dict rows.
            # For psycopg, we can use row_factory=dict_row.
            if self.config.driver == "postgres":
                import psycopg
                from psycopg.rows import dict_row

                conn.row_factory = dict_row  # type: ignore[attr-defined]
                cur = conn.cursor()
            else:
                cur = conn.cursor(dictionary=True)

            try:
                cur.execute(sql, params or ())
                rows = cur.fetchall()
                # psycopg returns list[dict], mysql returns list[dict]
                return list(rows)
            finally:
                cur.close()
        except Exception as e:
            raise DatabaseError(str(e)) from e
        finally:
            conn.close()


def build_database(config: DbConfig) -> Database:
    if config.driver == "postgres":
        return Database(config=config, dialect=PostgresDialect())
    if config.driver == "mysql":
        return Database(config=config, dialect=MySqlDialect())
    raise DatabaseError(f"Unsupported driver: {config.driver}")
