-- ==========================================
-- Drop tables if they already exist
-- ==========================================

DROP TABLE IF EXISTS Comments;
DROP TABLE IF EXISTS Posts;
DROP TABLE IF EXISTS Users;
DROP TABLE IF EXISTS Campus;
DROP TABLE IF EXISTS Floors;
DROP TABLE IF EXISTS Rooms;
DROP TABLE IF EXISTS Status;
DROP TABLE IF EXISTS Categories;

-- ==========================================
-- Users
-- ==========================================

CREATE TABLE Users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id VARCHAR(10) NOT NULL,
    name VARCHAR(30) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    is_deleted BOOLEAN DEFAULT FALSE,
    is_verified BOOLEAN DEFAULT FALSE,
    verification_code TEXT,
    verification_expires_at DATETIME,
);

-- ==========================================
-- Campus
-- ==========================================

CREATE TABLE Campus (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    campus_name VARCHAR(30) NOT NULL UNIQUE,
    is_deleted BOOLEAN DEFAULT FALSE,
);

-- ==========================================
-- Floors
-- ==========================================

CREATE TABLE Floors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    floor_name VARCHAR(20) NOT NULL UNIQUE,
    is_deleted BOOLEAN DEFAULT FALSE,
);

-- ==========================================
-- Rooms
-- ==========================================

CREATE TABLE Rooms (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    room_name VARCHAR(20) NOT NULL UNIQUE,
    is_deleted BOOLEAN DEFAULT FALSE,
);

-- ==========================================
-- Status
-- ==========================================

CREATE TABLE Status (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    status_text VARCHAR(20) NOT NULL UNIQUE,
    is_deleted BOOLEAN DEFAULT FALSE,
);

-- ==========================================
-- Categories
-- ==========================================

CREATE TABLE Categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_text VARCHAR(50) NOT NULL UNIQUE,
    is_deleted BOOLEAN DEFAULT FALSE,
);

-- ==========================================
-- Posts
-- ==========================================

CREATE TABLE Posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER NOT NULL,

    title VARCHAR(100) NOT NULL,
    description TEXT NOT NULL,

    category_id INTEGER NOT NULL,
    status_id INTEGER NOT NULL,

    campus_id INTEGER NOT NULL,
    floor_id INTEGER NOT NULL,
    room_id INTEGER NOT NULL,

    date_occurred DATE NOT NULL,

    image_path TEXT,

    is_resolved BOOLEAN DEFAULT FALSE,

    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    is_deleted BOOLEAN DEFAULT FALSE,

    FOREIGN KEY(user_id) REFERENCES Users(id),

    FOREIGN KEY(category_id) REFERENCES Categories(id),
    FOREIGN KEY(status_id) REFERENCES Status(id),

    FOREIGN KEY(campus_id) REFERENCES Campus(id),
    FOREIGN KEY(floor_id) REFERENCES Floors(id),
    FOREIGN KEY(room_id) REFERENCES Rooms(id)
);

-- ==========================================
-- Comments
-- ==========================================

CREATE TABLE Comments (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    post_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,

    reply_to_id INTEGER,

    message TEXT NOT NULL,

    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    is_deleted BOOLEAN DEFAULT FALSE,

    FOREIGN KEY(post_id) REFERENCES Posts(id),
    FOREIGN KEY(user_id) REFERENCES Users(id),
    FOREIGN KEY(reply_to_id) REFERENCES Comments(id)

);

