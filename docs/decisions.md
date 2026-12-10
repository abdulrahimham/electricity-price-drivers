# Decision Log

Choices where a reasonable data person could have gone the other way: what I picked, what I compared it to, why, and what I gave up.

## 001. uv for Python, packages and environments

- **Date:** 2026-12-07
- **Decision:** Use uv to install Python, create the virtual environment and manage packages.
- **Alternatives:** pip with requirements.txt, Poetry, conda.
- **Why:** uv writes a lockfile (uv.lock) that pins the exact version of every package, including the packages my packages depend on, so GitHub Actions and Docker get the same setup I have. A hand-written requirements.txt only pins what I remember to list. Poetry also locks versions, but uv is faster and installs Python itself, so one tool covers everything. conda is built for non-Python dependencies like GPU toolkits, which this project doesn't need.
- **Tradeoff:** uv is newer than pip, so some tutorials won't match.


## 002. DuckDB as the database

- **Date:** 2026-12-09
- **Decision:** Store raw and cleaned data in a single DuckDB file.
- **Alternatives:** PostgreSQL (which I know from class), SQLite, plain CSV or Parquet files.
- **Why:** This is an analytics project. Most queries look like "average price by state and year," which scan thousands of rows at once, and DuckDB is built for that. Postgres and SQLite are built for apps that save and look up one row at a time. DuckDB's SQL is based on Postgres, so what I learned in class still applies. It also runs inside Python with no server, so the same file works on my laptop, in GitHub Actions and in Docker. Postgres would need a running server in all three places, plus a database hosted online 24/7 for the public dashboard. With DuckDB, the dashboard just reads a file. Plain files would skip SQL, so I'd lose dbt and its data tests.
- **Tradeoff:** Only one program can write to the file at a time, so it wouldn't work for an app where many users save data. Here, only the pipeline writes and the dashboard only reads. DuckDB is also less widely used than Postgres, so some reviewers may not know it.