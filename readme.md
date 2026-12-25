# SmartLogi – Smart Delivery Management System (API)

REST API built with FastAPI to manage SmartLogi parcels: senders, recipients, couriers, zones,
parcels, delivery history and a support chatbot.

## Stack
FastAPI · Pydantic 2 · SQLAlchemy 2 · PostgreSQL (Docker) · Alembic · pydantic-settings · httpx · logging

## Architecture
Modular monolith, one folder per feature: `Router -> Service -> Repository -> Database`.

```
app/
  core/          config (.env), database session, exceptions + global handlers, pagination
  dependencies/  Depends() wiring (session -> repository -> service)
  parcels/       models, schemas, mapper, repository, service, router
  clients/  recipients/  couriers/  zones/   same structure
  history/       delivery history (written automatically by the parcel service)
  chatbot/       support chatbot, isolated: no database, calls the model with httpx
alembic/         database migrations
```

- Router: HTTP only, no business logic.
- Service: business rules, logging, raises custom exceptions.
- Repository: database queries only.
- Mapper (`mapper.py`): explicit SQLAlchemy model -> Pydantic schema conversion.

Business rule: creating a parcel and every status change add a row to `delivery_history`.

## Setup
```bash
cp .env.example .env            # then fill in the values
docker compose up -d            # PostgreSQL
python -m venv .venv
.venv/Scripts/pip install -r requirements.txt   # (Linux/Mac: .venv/bin/pip)
.venv/Scripts/alembic upgrade head              # create the tables
.venv/Scripts/python -m app.auth.create_manager admin@smartlogi.ma <password>   # first manager account
.venv/Scripts/uvicorn app.main:app --reload
```
Swagger: http://localhost:8000/docs

## Authentication (JWT)
- `POST /auth/register`: a sender creates an account (role `CLIENT_EXPEDITEUR` + client profile).
- `POST /auth/login`: returns one short-lived access token (`sub`, `role`, `exp`).
- `GET /auth/me`: the logged-in user.
- `POST /auth/couriers`: the manager creates a login for an existing courier (role `LIVREUR`).
- Managers (`GESTIONNAIRE`) are created with `python -m app.auth.create_manager`.

Passwords are hashed with bcrypt. `JWT_SECRET_KEY`, `JWT_ALGORITHM` and
`ACCESS_TOKEN_EXPIRE_MINUTES` come from `.env`. In Swagger, click **Authorize** and paste the token.

Roles are checked in the routers with `Depends(require_roles(...))`, ownership in the services.
No token or a bad/expired token: 401. Wrong role or not your parcel: 403.

| Role | Can do |
|---|---|
| GESTIONNAIRE | Everything: CRUD, assignment, history, search, filters, courier accounts |
| LIVREUR | See his assigned parcels and update their status |
| CLIENT_EXPEDITEUR | Create delivery requests (and recipients), see his own parcels |
| Recipient (no account) | `GET /public/colis/{id}/statut`: status, last update, destination city |
| Everyone | `POST /chatbot/ask` |

## Main endpoints
| Method | Path | Purpose |
|---|---|---|
| POST | `/parcels/` | Create a delivery request (status `CREATED`) |
| GET | `/parcels/` | List with pagination, filters, search, sort |
| GET | `/parcels/{id}` | Parcel status (recipient tracking) |
| PUT | `/parcels/{id}` | Correct parcel information |
| PATCH | `/parcels/{id}/status` | Change status (+ history line) |
| PATCH | `/parcels/{id}/assign` | Assign to a courier |
| GET | `/parcels/{id}/history` | Full history |
| DELETE | `/parcels/{id}` | Delete |
| CRUD | `/clients`, `/recipients`, `/couriers`, `/zones` | Paginated lists with `search`, `sort_by`, `order` |
| POST | `/chatbot/ask` | Ask the support chatbot |

Parcel list query parameters: `page`, `size`, `status`, `priority`, `city`, `zone_id`,
`courier_id` (a courier's parcels), `client_id` (a sender's parcels), `recipient_id`,
`search`, `sort_by`, `order`.

Statuses: `CREATED -> COLLECTED -> IN_STOCK -> IN_TRANSIT -> DELIVERED`. Priorities: `LOW`, `NORMAL`, `HIGH`.

## Errors
All errors return `{"error": "...", "detail": "..."}`: 401 not authenticated, 403 forbidden,
404 not found, 400 business rule or invalid link, 422 validation, 503 chatbot unavailable.

## Chatbot
Set `CHATBOT_API_KEY` in `.env`. The chatbot calls the model's REST API
(`CHATBOT_API_URL`, `CHATBOT_MODEL`) with httpx and only knows how the service works and what the
statuses mean; it never reads the database.
