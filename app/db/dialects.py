from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class SqlDialect(Protocol):
    """Small abstraction layer for SQL syntax differences."""

    def schema_sql(self) -> str: ...
    def indexes_sql(self) -> str: ...

    def upsert_room_sql(self) -> str: ...
    def upsert_student_sql(self) -> str: ...

    def age_years_expr(self, birthday_column: str) -> str: ...


@dataclass(frozen=True)
class PostgresDialect:
    def schema_sql(self) -> str:
        return """    CREATE TABLE IF NOT EXISTS rooms (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    birthday DATE NOT NULL,
    sex CHAR(1) NOT NULL CHECK (sex IN ('M', 'F')),
    room_id INTEGER NOT NULL REFERENCES rooms(id)
);
"""

    def indexes_sql(self) -> str:
        return """    -- Helps JOIN students->rooms and GROUP BY room_id
CREATE INDEX IF NOT EXISTS idx_students_room_id ON students(room_id);

-- Helps mixed-sex query (grouping by room_id and filtering by sex)
CREATE INDEX IF NOT EXISTS idx_students_room_id_sex ON students(room_id, sex);

-- Helps age aggregations per room (MIN/MAX/AVG by room_id)
CREATE INDEX IF NOT EXISTS idx_students_room_id_birthday ON students(room_id, birthday);
"""

    def upsert_room_sql(self) -> str:
        return """    INSERT INTO rooms (id, name)
VALUES (%s, %s)
ON CONFLICT (id) DO UPDATE SET name = EXCLUDED.name;
"""

    def upsert_student_sql(self) -> str:
        return """    INSERT INTO students (id, name, birthday, sex, room_id)
VALUES (%s, %s, %s, %s, %s)
ON CONFLICT (id) DO UPDATE SET
    name = EXCLUDED.name,
    birthday = EXCLUDED.birthday,
    sex = EXCLUDED.sex,
    room_id = EXCLUDED.room_id;
"""

    def age_years_expr(self, birthday_column: str) -> str:
        # AGE() gives an interval; EXTRACT(YEAR ...) returns integer years
        return f"EXTRACT(YEAR FROM AGE(CURRENT_DATE, {birthday_column}))"


@dataclass(frozen=True)
class MySqlDialect:
    def schema_sql(self) -> str:
        return """    CREATE TABLE IF NOT EXISTS rooms (
    id INT PRIMARY KEY,
    name VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS students (
    id INT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    birthday DATE NOT NULL,
    sex CHAR(1) NOT NULL,
    room_id INT NOT NULL,
    CONSTRAINT fk_students_room FOREIGN KEY (room_id) REFERENCES rooms(id),
    CONSTRAINT chk_students_sex CHECK (sex IN ('M','F'))
);
"""

    def indexes_sql(self) -> str:
        # MySQL < 8 doesn't support IF NOT EXISTS for CREATE INDEX;
        # we provide plain CREATE INDEX statements in migrations too.
        return """    CREATE INDEX idx_students_room_id ON students(room_id);
CREATE INDEX idx_students_room_id_sex ON students(room_id, sex);
CREATE INDEX idx_students_room_id_birthday ON students(room_id, birthday);
"""

    def upsert_room_sql(self) -> str:
        return """    INSERT INTO rooms (id, name)
VALUES (%s, %s)
ON DUPLICATE KEY UPDATE name = VALUES(name);
"""

    def upsert_student_sql(self) -> str:
        return """    INSERT INTO students (id, name, birthday, sex, room_id)
VALUES (%s, %s, %s, %s, %s)
ON DUPLICATE KEY UPDATE
    name = VALUES(name),
    birthday = VALUES(birthday),
    sex = VALUES(sex),
    room_id = VALUES(room_id);
"""

    def age_years_expr(self, birthday_column: str) -> str:
        # TIMESTAMPDIFF returns integer years
        return f"TIMESTAMPDIFF(YEAR, {birthday_column}, CURDATE())"
