CREATE DATABASE moviestream;
USE moviestream;

CREATE TABLE users (
    user_id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    location VARCHAR(50),
    subscription_tier VARCHAR(20)
);

CREATE TABLE watch_history (
    watch_id INT PRIMARY KEY,
    user_id INT,
    movie_title VARCHAR(100),
    genre VARCHAR(50),
    watch_date DATE,
    watch_time_min INT,
    rating INT,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);
