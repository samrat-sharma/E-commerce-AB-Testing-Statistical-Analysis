-- SQLite: import data/experiment.csv as experiment before running.
SELECT variant, COUNT(*) AS users, SUM(converted) AS conversions,
 AVG(1.0 * converted) AS conversion_rate
FROM experiment GROUP BY variant;
SELECT variant, device, COUNT(*) AS users, AVG(1.0 * converted) AS conversion_rate
FROM experiment GROUP BY variant, device;
SELECT user_id, COUNT(*) AS records FROM experiment GROUP BY user_id HAVING COUNT(*) > 1;
