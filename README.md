# Clients–Projects API (Django + DRF + MySQL)

Implements the machine test:
- Clients CRUD
- Nested project creation per client and assign existing users
- List projects assigned to logged-in user
- JWT auth with SimpleJWT
- MySQL database

## Quickstart

1) Create venv & install deps
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2) Configure `.env` with your MySQL creds (already included with defaults).

3) Create DB in MySQL:
```sql
CREATE DATABASE clients_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

4) Migrate & run
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

5) Auth
- Obtain token: POST /api/token/ {"username","password"}
- Use Authorization: Bearer <access>

6) Endpoints
- GET /clients/
- POST /clients/
- GET /clients/{id}/
- PUT/PATCH /clients/{id}/
- DELETE /clients/{id}/
- POST /clients/{id}/projects/   (body: {"project_name":"...", "users":[1,2]})
- GET /projects/                  (projects assigned to logged-in user)
