# MyApp authentication demo (FastAPI + PostgreSQL)

This is a starter authentication app for an application you own. It is not an Instagram login integration and must not be used to collect credentials for third-party services.

## 1. Create a local PostgreSQL role and database

Run in pgAdmin Query Tool as a PostgreSQL administrator (change the password):

```sql
CREATE ROLE app_user WITH LOGIN PASSWORD 'CHANGE_ME_TO_A_STRONG_PASSWORD';
CREATE DATABASE my_auth_db OWNER app_user;
```

If the database already exists, do not run `CREATE DATABASE` again. Connect to `my_auth_db`; the API creates the `users` table at startup.

## 2. Configure environment

Copy `.env.example` to `.env` in the project root. Replace the database password and set a long random JWT secret. Keep `.env` private and never commit it.

Example URL:
`postgresql+psycopg://app_user:YOUR_PASSWORD@localhost:5432/my_auth_db`

## 3. Install and start API (Windows PowerShell)

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd ..
uvicorn backend.main:app --reload
```

API docs: http://127.0.0.1:8000/docs
Health check: http://127.0.0.1:8000/health

## 4. Start frontend

In a second terminal:

```powershell
cd frontend
py -m http.server 5500
```

Open http://127.0.0.1:5500

## 5. Users table

At API startup, SQLAlchemy creates this table if it does not exist:

- id: integer primary key
- email: unique email address
- password_hash: Argon2 password hash (never plaintext)
- email_verified: boolean
- created_at: timestamp

The API validates email syntax using Pydantic EmailStr. This does not prove mailbox ownership; real ownership verification requires sending a verification email.

## Important production notes

- Use HTTPS.
- Restrict CORS to your exact frontend origin.
- Add email ownership verification, rate limiting, password reset and monitoring before production.
- Store secrets in environment variables / a secret manager.
- Prefer secure HttpOnly cookies for browser sessions, with appropriate CSRF protection.
- Do not use this form to collect credentials for Instagram, Facebook, or another third-party account.
