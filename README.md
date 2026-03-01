# 🚀 FastAPI JWT Auth + RBAC Backend

Production-ready FastAPI backend implementing:

* ✅ Email/Username + Password Authentication
* ✅ Secure bcrypt password hashing
* ✅ JWT Access Tokens
* ✅ JWT Refresh Tokens
* ✅ Redis-backed refresh token validation
* ✅ Role-Based Access Control (RBAC)
* ✅ Async SQLAlchemy 2.0 (PostgreSQL)
* ✅ Dockerized setup (API + Postgres + Redis)
* ✅ Async integration tests (pytest)
* ✅ Clean layered architecture

---

# 🏗 Architecture

```
app/
 ├── api/
 │    └── v1/
 │         ├── auth.py
 │         └── protected.py
 ├── core/
 │    ├── config.py
 │    ├── security.py
 │    ├── redis.py
 │    └── constants.py
 ├── db/
 │    ├── base.py
 │    ├── session.py
 │    └── models/
 │         ├── user.py
 │         └── resource.py
 ├── services/
 │    ├── auth_service.py
 │    ├── user_service.py
 │    └── resource_service.py
 └── main.py
```

---

# 🧰 Tech Stack

* **FastAPI**
* **SQLAlchemy 2.0 (async)**
* **PostgreSQL**
* **Redis**
* **bcrypt**
* **PyJWT**
* **Docker**
* **pytest + httpx**

---

# ⚙️ Setup (Local - Without Docker)

### 1️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Configure Environment

Create `.env`:

```
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/app
REDIS_URL=redis://localhost:6379/0
JWT_SECRET_KEY=super-secret-change-me
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7
```

---

### 4️⃣ Run App

```bash
uvicorn app.main:app --reload
```

---

# 🐳 Docker Setup

### 1️⃣ Build & Start

```bash
docker compose build
docker compose up -d
```

---

### 2️⃣ Stop

```bash
docker compose down
```

---

### 3️⃣ Restart API Only

```bash
docker compose restart api
```

---

# 🔐 API Endpoints

Base URL:

```
http://localhost:8000
```

---

## 🟢 Health

```
GET /health
```

---

## 🔑 Auth

### Register

```
POST /auth/register
```

Body:

```json
{
  "email": "admin@example.com",
  "username": "admin1",
  "password": "password123",
  "role": "admin"
}
```

---

### Login

```
POST /auth/login
```

Returns:

```json
{
  "access_token": "...",
  "refresh_token": "...",
  "token_type": "bearer"
}
```

---

### Refresh Token

```
POST /auth/refresh
```

---

### Logout (Revoke Refresh)

```
POST /auth/logout
```

---

# 🔒 Protected Routes

### User Dashboard

```
GET /data/dashboard
Authorization: Bearer <access_token>
```

---

### Admin Only Route

```
GET /data/admin
Authorization: Bearer <admin_access_token>
```

---

# 🔁 Refresh Token Flow

* Login → receive access + refresh
* Use access for protected routes
* When expired → call `/auth/refresh`
* On logout → refresh token revoked in Redis

---

# 🧪 Running Tests

```bash
pytest -v
```

* Uses SQLite async test DB
* Uses Fake Redis
* Fully async integration tests
* All endpoints covered

---

# 🔐 Security Features

* bcrypt password hashing
* JWT signed with secret key
* Access & refresh token separation
* Refresh tokens stored in Redis
* Token revocation support
* Role-based access control
* Timezone-aware token expiration

---

# 🗄 Database Schema

### Users

| Column          | Type        |
| --------------- | ----------- |
| id              | VARCHAR(36) |
| email           | VARCHAR     |
| username        | VARCHAR     |
| hashed_password | VARCHAR     |
| role            | VARCHAR     |

---

### Resources

| Column        | Type        |
| ------------- | ----------- |
| id            | VARCHAR(36) |
| name          | VARCHAR     |
| content       | TEXT        |
| required_role | VARCHAR     |

---
