# FastAPI Demo Microservice

This project is a teaching scaffold for junior developers to learn the house FastAPI template. It shows:

- Layered structure (controllers/views → logic → data layer → Mongo/Redis setup).
- Custom response wrapper (`DemoMS.core.Response`) and proxy-based messaging.
- Auth wiring placeholders (admin routes temporarily open while token issues are fixed).
- Dockerized dev stack with live reload (API + MongoDB + Redis).

## Run locally (docker-compose)

```bash
docker-compose up -d --build
```

- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- Rebuild picks up code changes via bind mounts.

## Key routes

- Health: `GET /health/`
- Notes (admin namespace, temporarily no auth):
	- `POST /demo/admin/notes` – create note (returns id only)
	- `GET /demo/admin/notes` – list recent notes
	- `GET /demo/admin/notes/summary` – content length summary
	- `GET /demo/admin/notes/{note_id}` – fetch one
	- `PUT /demo/admin/notes/{note_id}` – partial update
	- `DELETE /demo/admin/notes/{note_id}` – delete

## Payload examples

- Create

```json
{
	"title": "First note",
	"content": "Something to remember"
}
```

- Update (partial)

```json
{
	"title": "Updated title"
}
```

## Code map

- Controllers (routing): `DemoMS/controllers/views/view.py`
- Logic layer (use-cases): `DemoMS/controllers/logic/logic.py`
- Data layer (Mongo): `DemoMS/data/common.py`, `DemoMS/data/implements.py`
- Models: `DemoMS/controllers/models/*`
- Core plumbing (responses/jwt/proxies): `DemoMS/core/*`

## Notes for juniors

- Responses: use `Response(data=..., message=..., status_code=...)`; `success` is derived automatically.
- ObjectId handling is done via `DemoMS.core.hydantic.ObjectId` and model aliases (`_id`).
- Admin auth is temporarily disabled in `controllers/views/__init__.py`; restore permissions once token handling is fixed.
