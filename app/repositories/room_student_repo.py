from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, List
from app.db.database import Database

@dataclass(frozen=True)
class RoomStudentRepository:
    db: Database

    def rooms_with_student_count(self) -> List[Dict[str, Any]]:
        sql = '''
        SELECT r.id AS room_id, r.name AS room_name, COUNT(s.id) AS student_count
        FROM rooms r
        LEFT JOIN students s ON s.room_id = r.id
        GROUP BY r.id, r.name
        ORDER BY r.id
        '''.strip()
        return self.db.query(sql)

    def five_smallest_avg_age_rooms(self) -> List[Dict[str, Any]]:
        age = self.db.dialect.age_years_expr("s.birthday")
        sql = f'''
        SELECT r.id AS room_id, r.name AS room_name, AVG({age}) AS avg_age_years
        FROM rooms r
        JOIN students s ON s.room_id = r.id
        GROUP BY r.id, r.name
        ORDER BY avg_age_years ASC
        LIMIT 5
        '''.strip()
        return self.db.query(sql)

    def five_largest_age_diff_rooms(self) -> List[Dict[str, Any]]:
        age = self.db.dialect.age_years_expr("s.birthday")
        sql = f'''
        SELECT r.id AS room_id, r.name AS room_name,
               (MAX({age}) - MIN({age})) AS age_diff_years
        FROM rooms r
        JOIN students s ON s.room_id = r.id
        GROUP BY r.id, r.name
        ORDER BY age_diff_years DESC
        LIMIT 5
        '''.strip()
        return self.db.query(sql)

    def mixed_sex_rooms(self) -> List[Dict[str, Any]]:
        sql = '''
        SELECT r.id AS room_id, r.name AS room_name
        FROM rooms r
        JOIN students s ON s.room_id = r.id
        GROUP BY r.id, r.name
        HAVING COUNT(DISTINCT s.sex) > 1
        ORDER BY r.id
        '''.strip()
        return self.db.query(sql)
