# CHANGES.md – Task 2: URL Shortener

## 🐞 Problems in Legacy Code

- Only a placeholder health check route was implemented
- No actual logic for shortening or redirecting URLs
- No input validation for incoming URLs
- No statistics endpoint or database tracking
- No use of SQLAlchemy or data persistence
- No unique short code generation
- No analytics such as click tracking

---

## ✅ Refactoring & Enhancements Implemented

- Implemented full **Flask-based URL Shortener API** from scratch
- Used **Flask-SQLAlchemy** to define a `ShortURL` model for persistent storage
- Generated secure, random **6-character short codes**
- Added **click tracking** and `created_at` timestamp logging
- Built three complete endpoints:
  - `POST /api/shorten` – Accepts long URL, returns shortened link
  - `GET /<short_code>` – Redirects to original URL and tracks click count
  - `GET /api/stats/<short_code>` – Returns original URL, click count, creation time
- Added **regex-based URL validation**
- Ensured **idempotency**: if same long URL is submitted again, returns same short code
- Added **health check** endpoints: `/` and `/api/health`
- Returned all responses in proper **JSON format with HTTP status codes**
- Persisted data in local `urls.db` using SQLAlchemy ORM

---

## 🛠️ Technologies Used

- Python 3.12
- Flask 2.3
- Flask-SQLAlchemy
- SQLite (local development)
- Postman (for API testing)

---

## 🧪 Testing Strategy

- Used Postman to test all endpoints manually:
  - Short URL creation
  - Redirection to long URL
  - Stats retrieval after redirection
- Confirmed behavior with multiple links and re-runs
- Verified database persistence between runs

---

## 🤖 AI Usage Acknowledgement

- Used **ChatGPT** as a coding assistant for:
  - Flask-SQLAlchemy setup and best practices
  - Error troubleshooting and validation techniques
  - Writing user-friendly Postman request steps

> All suggestions were reviewed and manually tested.  
> AI was used as a learning and productivity assistant, not a code generator.

---

## ⏭️ Future Enhancements (If Given More Time)

- Add support for **custom short codes**
- Add **expiration timestamps** for temporary URLs
- Add **unit tests** using `unittest` or `pytest`
- Use **JWT authentication** for shortening as a logged-in user
- Create a lightweight **frontend** (HTML/JS) for submitting URLs
- Add **OpenAPI docs** for developer integration
- Deploy to **Render**, **Vercel**, or **Railway**

