from __future__ import annotations

import datetime as _dt
from dataclasses import dataclass
from typing import Any, Iterable, List, Mapping, Sequence, Tuple

from app.db.database import IDatabase
from app.utils.json_reader import read_json_array


class DataValidationError(RuntimeError):
    pass


def _parse_birthday(value: str) -> _dt.date:
    # Input example: "2011-08-22T00:00:00.000000"
    try:
        dt = _dt.datetime.fromisoformat(value)
        return dt.date()
    except Exception as e:
        raise DataValidationError(f"Invalid birthday format: {value!r}") from e


@dataclass
class DataLoader:
    db: IDatabase
    batch_size: int = 1000

    def init_schema(self) -> None:
        self.db.execute_script(self.db.dialect.schema_sql())

    def create_indexes(self) -> None:
        self.db.execute_script(self.db.dialect.indexes_sql())

    def load_rooms(self, rooms_path: str) -> int:
        rooms = read_json_array(rooms_path)
        params: List[Sequence[Any]] = []
        for r in rooms:
            if "id" not in r or "name" not in r:
                raise DataValidationError(f"Room row must contain id and name, got: {r}")
            params.append((int(r["id"]), str(r["name"])))

        sql = self.db.dialect.upsert_room_sql()
        self._batched_executemany(sql, params)
        return len(params)

    def load_students(self, students_path: str) -> int:
        students = read_json_array(students_path)
        params: List[Sequence[Any]] = []
        for s in students:
            # expected keys: id, name, birthday, sex, room
            missing = [k for k in ("id", "name", "birthday", "sex", "room") if k not in s]
            if missing:
                raise DataValidationError(f"Student row missing keys {missing}: {s}")

            sid = int(s["id"])
            name = str(s["name"])
            birthday = _parse_birthday(str(s["birthday"]))
            sex = str(s["sex"]).upper().strip()
            if sex not in ("M", "F"):
                raise DataValidationError(f"Student sex must be 'M' or 'F', got {sex!r} for id={sid}")
            room_id = int(s["room"])

            params.append((sid, name, birthday, sex, room_id))

        sql = self.db.dialect.upsert_student_sql()
        self._batched_executemany(sql, params)
        return len(params)

    def _batched_executemany(self, sql: str, params: List[Sequence[Any]]) -> None:
        if not params:
            return
        for i in range(0, len(params), self.batch_size):
            batch = params[i : i + self.batch_size]
            self.db.executemany(sql, batch)
