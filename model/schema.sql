PRAGMA foreign_keys = ON;

-- =========================
-- Lookup Tables
-- =========================

CREATE TABLE IF NOT EXISTS PostType (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    post_type VARCHAR(10) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS Category (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_text VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS Campus (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    campus_name VARCHAR(30) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS Building (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    building_name VARCHAR(30) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS Floors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    floor_name VARCHAR(20) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS Rooms (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    room_name VARCHAR(20) NOT NULL UNIQUE
);

-- =========================
-- Posts
-- =========================

CREATE TABLE IF NOT EXISTS Posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    post_type INTEGER NOT NULL,
    category_id INTEGER NOT NULL,

    user_name VARCHAR(30) NOT NULL,
    user_student_id VARCHAR(10) NOT NULL,
    user_contact TEXT NOT NULL,

    description TEXT,

    campus_location INTEGER NOT NULL,
    building_location INTEGER NOT NULL,
    floor INTEGER NOT NULL,
    room_no INTEGER NOT NULL,

    submission_location TEXT NOT NULL,

    date_occurred DATE NOT NULL,
    time_occurred TIME NOT NULL,

    image_path VARCHAR(255),

    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (post_type) REFERENCES PostType(id),
    FOREIGN KEY (category_id) REFERENCES Category(id),
    FOREIGN KEY (campus_location) REFERENCES Campus(id),
    FOREIGN KEY (building_location) REFERENCES Building(id),
    FOREIGN KEY (floor) REFERENCES Floors(id),
    FOREIGN KEY (room_no) REFERENCES Rooms(id)
);

-- =========================
-- Comments
-- =========================

CREATE TABLE IF NOT EXISTS Comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    post_id INTEGER NOT NULL,

    user_name VARCHAR(30) NOT NULL,
    user_student_id VARCHAR(10) NOT NULL,
    user_contact TEXT NOT NULL,

    message TEXT NOT NULL,

    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (post_id) REFERENCES Posts(id) ON DELETE CASCADE
);