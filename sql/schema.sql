PRAGMA foreign_keys = ON;

-- USERS TABLE
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT NOT NULL
);

-- MOVIES TABLE
CREATE TABLE IF NOT EXISTS movies (
    movie_id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_name TEXT NOT NULL,
    genre TEXT NOT NULL,
    duration INTEGER NOT NULL,
    language TEXT NOT NULL,
    rating REAL
);

-- THEATERS TABLE
CREATE TABLE IF NOT EXISTS theaters (
    theater_id INTEGER PRIMARY KEY AUTOINCREMENT,
    theater_name TEXT NOT NULL,
    location TEXT NOT NULL
);

-- SHOWS TABLE
CREATE TABLE IF NOT EXISTS shows (
    show_id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id INTEGER NOT NULL,
    theater_id INTEGER NOT NULL,
    show_date TEXT NOT NULL,
    show_time TEXT NOT NULL,
    price REAL NOT NULL,

    FOREIGN KEY (movie_id)
        REFERENCES movies(movie_id),

    FOREIGN KEY (theater_id)
        REFERENCES theaters(theater_id)
);

-- BOOKINGS TABLE
CREATE TABLE IF NOT EXISTS bookings (
    booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    show_id INTEGER NOT NULL,
    seats_booked INTEGER NOT NULL,
    booking_date TEXT NOT NULL,
    total_amount REAL NOT NULL,

    FOREIGN KEY (user_id)
        REFERENCES users(user_id),

    FOREIGN KEY (show_id)
        REFERENCES shows(show_id)
);

-- PAYMENTS TABLE
CREATE TABLE IF NOT EXISTS payments (
    payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    booking_id INTEGER NOT NULL,
    payment_method TEXT NOT NULL,
    payment_status TEXT NOT NULL,

    FOREIGN KEY (booking_id)
        REFERENCES bookings(booking_id)
);

-- VIEW (Module X)
CREATE VIEW IF NOT EXISTS booking_summary AS
SELECT
    b.booking_id,
    u.name,
    m.movie_name,
    t.theater_name,
    s.show_date,
    s.show_time,
    b.seats_booked,
    b.total_amount
FROM bookings b
JOIN users u
    ON b.user_id = u.user_id
JOIN shows s
    ON b.show_id = s.show_id
JOIN movies m
    ON s.movie_id = m.movie_id
JOIN theaters t
    ON s.theater_id = t.theater_id;

-- INDEXES
CREATE INDEX IF NOT EXISTS idx_movie
ON movies(movie_name);

CREATE INDEX IF NOT EXISTS idx_booking
ON bookings(user_id);