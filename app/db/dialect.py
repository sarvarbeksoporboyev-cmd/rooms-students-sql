from __future__ import annotations
from abc import ABC, abstractmethod

class Dialect(ABC):
    @abstractmethod
    def age_years_expr(self, birthday_col: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def schema_sql(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def indexes_sql(self) -> str:
        raise NotImplementedError

class MySqlDialect(Dialect):
    def age_years_expr(self, birthday_col: str) -> str:
        return f"TIMESTAMPDIFF(YEAR, {birthday_col}, CURDATE())"

    def schema_sql(self) -> str:
        return '''
        CREATE TABLE IF NOT EXISTS rooms (
            id BIGINT PRIMARY KEY,
            name VARCHAR(255) NOT NULL
        );

        CREATE TABLE IF NOT EXISTS students (
            id BIGINT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            birthday DATE NOT NULL,
            sex CHAR(1) NOT NULL,
            room_id BIGINT NOT NULL,
            CONSTRAINT fk_students_room
                FOREIGN KEY (room_id) REFERENCES rooms(id)
                ON DELETE RESTRICT ON UPDATE CASCADE,
            CONSTRAINT chk_students_sex CHECK (sex IN ('m','f'))
        );
        '''.strip()

    def indexes_sql(self) -> str:
        return '''
        CREATE INDEX IF NOT EXISTS idx_students_room_id   ON students (room_id);
        CREATE INDEX IF NOT EXISTS idx_students_room_bday ON students (room_id, birthday);
        CREATE INDEX IF NOT EXISTS idx_students_room_sex  ON students (room_id, sex);
        '''.strip()

class PostgresDialect(Dialect):
    def age_years_expr(self, birthday_col: str) -> str:
        return f"EXTRACT(YEAR FROM age(current_date, {birthday_col}))"

    def schema_sql(self) -> str:
        return '''
        CREATE TABLE IF NOT EXISTS rooms (
            id BIGINT PRIMARY KEY,
            name TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS students (
            id BIGINT PRIMARY KEY,
            name TEXT NOT NULL,
            birthday DATE NOT NULL,
            sex CHAR(1) NOT NULL,
            room_id BIGINT NOT NULL REFERENCES rooms(id)
                ON DELETE RESTRICT ON UPDATE CASCADE,
            CONSTRAINT chk_students_sex CHECK (sex IN ('m','f'))
        );
        '''.strip()

    def indexes_sql(self) -> str:
        return '''
        CREATE INDEX IF NOT EXISTS idx_students_room_id   ON students (room_id);
        CREATE INDEX IF NOT EXISTS idx_students_room_bday ON students (room_id, birthday);
        CREATE INDEX IF NOT EXISTS idx_students_room_sex  ON students (room_id, sex);
        '''.strip()

def dialect_for(driver: str) -> Dialect:
    if driver == "mysql":
        return MySqlDialect()
    if driver == "postgres":
        return PostgresDialect()
    raise ValueError(f"Unknown driver: {driver}")
