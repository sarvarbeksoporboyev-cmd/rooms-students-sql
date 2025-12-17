-- Indexes for MySQL to optimize required queries
-- Note: MySQL doesn't support CREATE INDEX IF NOT EXISTS in many versions.

-- JOIN + GROUP BY room_id
CREATE INDEX idx_students_room_id ON students(room_id);

-- Mixed-sex query (group by room_id and split by sex)
CREATE INDEX idx_students_room_id_sex ON students(room_id, sex);

-- Age aggregates per room (MIN/MAX/AVG by room_id)
CREATE INDEX idx_students_room_id_birthday ON students(room_id, birthday);
