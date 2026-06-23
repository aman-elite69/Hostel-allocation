CREATE DATABASE IF NOT EXISTS hostel_db;
USE hostel_db;

CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    roll_no VARCHAR(50) NOT NULL UNIQUE,
    year INT NOT NULL,              -- 1, 2, 3, or 4
    preference VARCHAR(10) NOT NULL, -- 'AC' or 'Non-AC'
    status VARCHAR(20) DEFAULT 'pending' -- 'allocated' or 'waiting'
);

CREATE TABLE IF NOT EXISTS rooms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    room_no VARCHAR(20) NOT NULL UNIQUE,
    room_type VARCHAR(10) NOT NULL,  -- 'AC' or 'Non-AC'
    capacity INT NOT NULL,           -- max students allowed
    occupied INT DEFAULT 0           -- current students in room
);

CREATE TABLE IF NOT EXISTS allocations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    room_id INT,
    allocated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (room_id) REFERENCES rooms(id)
);

INSERT INTO rooms (room_no, room_type, capacity) VALUES
('A101', 'AC', 3),
('A102', 'AC', 3),
('B101', 'Non-AC', 4),
('B102', 'Non-AC', 4),
('B103', 'Non-AC', 3);