-- Which devices need repair?
SELECT * FROM devices WHERE status = 'Repair';

-- How many devices have each status?
SELECT status, COUNT(*) FROM devices GROUP BY status;

-- Which devices are spare?
SELECT * FROM devices WHERE status = 'Spare';