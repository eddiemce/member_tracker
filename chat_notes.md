## Chat notes – Member Tracker

- **App**: FastAPI + SQLite member-tracking web app created under `member_tracker/` with server-rendered Tailwind UI (list, search, detail, create/edit/delete members).
- **Local run**: From the project root with venv active, run:
  - `uvicorn member_tracker.main:app --reload --host 127.0.0.1 --port 8000`
- **Browser access**: Open `http://127.0.0.1:8000` in your browser (Chrome or default).
- **Vercel**: Basic config added (`vercel.json`, `api/index.py`, `requirements.txt`, `README_VERCEL.md`) using SQLite (ephemeral in serverless) with the option to later switch to a cloud database for persistence.

