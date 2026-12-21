# Campus Computer Lab Help Desk
CS-117 Open-Ended Lab. A small help desk for a university computer lab. All data is fictional.

## Files
- `index.html`, `style.css`: help desk web page
- `devices_raw.csv`, `devices_clean.csv`: device records before and after cleaning
- `devices.db`, `queries.sql`: SQLite database and three queries
- `backup_estimator.py`: backup size and time estimator with a low-space warning
- `report.md`: lab report

## How to run
- Web page: run `python -m http.server 8000`, then open http://localhost:8000
- Estimator: run `python backup_estimator.py`
- Queries: open `devices.db` in DB Browser for SQLite and run `queries.sql`
