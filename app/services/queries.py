from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Mapping

from app.db.database import IDatabase


@dataclass
class QueryService:
    db: IDatabase

    def rooms_and_student_count(self) -> List[Mapping[str, Any]]:
        sql = """    SELECT r.id AS room_id,
       r.name AS room_name,
       COUNT(s.id) AS student_count
FROM rooms r
LEFT JOIN students s ON s.room_id = r.id
GROUP BY r.id, r.name
ORDER BY r.id;
"""
        return self.db.fetch_all(sql)

    def five_rooms_smallest_avg_age(self) -> List[Mapping[str, Any]]:
        age = self.db.dialect.age_years_expr("s.birthday")
        sql = f"""    SELECT r.id AS room_id,
       r.name AS room_name,
       AVG({age}) AS avg_age
FROM rooms r
JOIN students s ON s.room_id = r.id
GROUP BY r.id, r.name
ORDER BY avg_age ASC
LIMIT 5;
"""
        return self.db.fetch_all(sql)

    def five_rooms_largest_age_diff(self) -> List[Mapping[str, Any]]:
        age = self.db.dialect.age_years_expr("s.birthday")
        sql = f"""    SELECT r.id AS room_id,
       r.name AS room_name,
       (MAX({age}) - MIN({age})) AS age_diff
FROM rooms r
JOIN students s ON s.room_id = r.id
GROUP BY r.id, r.name
ORDER BY age_diff DESC
LIMIT 5;
"""
        return self.db.fetch_all(sql)

    def rooms_with_mixed_sex(self) -> List[Mapping[str, Any]]:
        sql = """    SELECT r.id AS room_id,
       r.name AS room_name,
       SUM(CASE WHEN s.sex = 'M' THEN 1 ELSE 0 END) AS male_count,
       SUM(CASE WHEN s.sex = 'F' THEN 1 ELSE 0 END) AS female_count
FROM rooms r
JOIN students s ON s.room_id = r.id
GROUP BY r.id, r.name
HAVING SUM(CASE WHEN s.sex = 'M' THEN 1 ELSE 0 END) > 0
   AND SUM(CASE WHEN s.sex = 'F' THEN 1 ELSE 0 END) > 0
ORDER BY r.id;
"""
        return self.db.fetch_all(sql)

    def run_all(self) -> Dict[str, Any]:
        return {
            "rooms_student_count": self.rooms_and_student_count(),
            "five_smallest_avg_age": self.five_rooms_smallest_avg_age(),
            "five_largest_age_diff": self.five_rooms_largest_age_diff(),
            "mixed_sex_rooms": self.rooms_with_mixed_sex(),
        }
