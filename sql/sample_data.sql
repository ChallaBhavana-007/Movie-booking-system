-- USERS
INSERT INTO users
(name, email, phone)
VALUES
('Rahul', 'rahul@gmail.com', '9999999991'),
('Priya', 'priya@gmail.com', '9999999992'),
('Arjun', 'arjun@gmail.com', '9999999993');

-- MOVIES
INSERT INTO movies
(movie_name, genre, duration, language, rating)
VALUES
('Pushpa 2', 'Action', 180, 'Telugu', 8.5),
('Salaar', 'Action', 175, 'Telugu', 8.4),
('Leo', 'Action', 165, 'Tamil', 7.9),
('Kalki', 'Sci-Fi', 190, 'Telugu', 9.0);

-- THEATERS
INSERT INTO theaters
(theater_name, location)
VALUES
('PVR Cinemas', 'Hyderabad'),
('INOX', 'Secunderabad');

-- SHOWS
INSERT INTO shows
(movie_id, theater_id, show_date,
show_time, price)
VALUES
(1, 1, '2026-05-21', '10:00 AM', 250),
(2, 1, '2026-05-21', '02:00 PM', 220),
(3, 2, '2026-05-22', '06:00 PM', 200),
(4, 2, '2026-05-22', '09:00 PM', 300);