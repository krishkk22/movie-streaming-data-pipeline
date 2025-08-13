-- Step 1: Aggregate monthly watch time per user
CREATE VIEW monthly_watch_time AS
SELECT
    u.user_id,
    DATE_FORMAT(w.watch_date, '%Y-%m') AS month,
    SUM(w.watch_time_min) AS total_minutes
FROM watch_history w
JOIN users u ON u.user_id = w.user_id
GROUP BY u.user_id, DATE_FORMAT(w.watch_date, '%Y-%m');

-- Step 2: Categorize users into segments
CREATE VIEW user_segments AS
SELECT *,
    CASE
        WHEN total_minutes > 600 THEN 'Binge Watcher'
        WHEN total_minutes > 200 THEN 'Casual Viewer'
        ELSE 'New User'
    END AS segment
FROM monthly_watch_time;

-- Step 3: Generate recommendations based on segment
CREATE VIEW recommendations AS
SELECT us.*, 
    CASE
        WHEN segment = 'Binge Watcher' THEN 'Recommend Long Series'
        WHEN segment = 'Casual Viewer' THEN 'Recommend Short Movies'
        ELSE 'Recommend Trending Shows'
    END AS recommendation
FROM user_segments us;
