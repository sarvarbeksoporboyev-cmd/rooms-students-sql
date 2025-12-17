-- Schema for MySQL (many students -> one room)

CREATE TABLE IF NOT EXISTS rooms (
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
