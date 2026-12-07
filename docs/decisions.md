# Decision Log

Choices where a reasonable data person could have gone the other way: what I picked, what I compared it to, why, and what I gave up.

## 001. uv for Python, packages and environments

- **Date:** 2026-12-07
- **Decision:** Use uv to install Python, create the virtual environment and manage packages.
- **Alternatives:** pip with requirements.txt, Poetry, conda.
- **Why:** uv writes a lockfile (uv.lock) that pins the exact version of every package, including the packages my packages depend on, so GitHub Actions and Docker get the same setup I have. A hand-written requirements.txt only pins what I remember to list. Poetry also locks versions, but uv is faster and installs Python itself, so one tool covers everything. conda is built for non-Python dependencies like GPU toolkits, which this project doesn't need.
- **Tradeoff:** uv is newer than pip, so some tutorials won't match.