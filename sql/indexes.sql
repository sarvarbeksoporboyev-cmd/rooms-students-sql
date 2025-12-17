-- Index optimization SQL

-- Why these indexes:
-- 1) students(room_id): speeds JOIN rooms↔students and GROUP BY room_id.
-- 2) students(room_id, birthday): speeds MIN/MAX birthday per room (age diff).
-- 3) students(room_id, sex): speeds COUNT(DISTINCT sex) for mixed-sex rooms.

CREATE INDEX IF NOT EXISTS idx_students_room_id   ON students (room_id);
CREATE INDEX IF NOT EXISTS idx_students_room_bday ON students (room_id, birthday);
CREATE INDEX IF NOT EXISTS idx_students_room_sex  ON students (room_id, sex);
