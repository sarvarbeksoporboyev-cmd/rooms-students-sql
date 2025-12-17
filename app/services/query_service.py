from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict
from app.repositories.room_student_repo import RoomStudentRepository

@dataclass(frozen=True)
class QueryService:
    repo: RoomStudentRepository

    def run_all(self) -> Dict[str, Any]:
        return {
            "rooms_student_count": self.repo.rooms_with_student_count(),
            "five_smallest_avg_age_rooms": self.repo.five_smallest_avg_age_rooms(),
            "five_largest_age_diff_rooms": self.repo.five_largest_age_diff_rooms(),
            "mixed_sex_rooms": self.repo.mixed_sex_rooms(),
        }
