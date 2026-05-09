# DevTrack

DevTrack is a small Django backend API for tracking engineering issues. Reporters can file issues, and issues can be filtered by ID or status.

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

The API will run at:

```text
http://127.0.0.1:8000/
```

## Endpoints

| Method | URL | What it does |
| --- | --- | --- |
| POST | `/api/reporters/` | Create a reporter |
| GET | `/api/reporters/` | Get all reporters |
| GET | `/api/reporters/?id=1` | Get one reporter by ID |
| POST | `/api/issues/` | Create an issue |
| GET | `/api/issues/` | Get all issues |
| GET | `/api/issues/?id=1` | Get one issue by ID |
| GET | `/api/issues/?status=open` | Get issues by status |

## Sample reporter request

```json
{
    "id": 1,
    "name": "Aarav Sharma",
    "email": "aarav@example.com",
    "team": "backend"
}
```

## Sample issue request

```json
{
    "id": 1,
    "title": "Login button not working on mobile",
    "description": "Users on iOS 17 cannot tap the login button",
    "status": "open",
    "priority": "critical",
    "reporter_id": 1
}
```

## Sample success response

```json
{
    "id": 1,
    "title": "Login button not working on mobile",
    "description": "Users on iOS 17 cannot tap the login button",
    "status": "open",
    "priority": "critical",
    "reporter_id": 1,
    "created_at": "2026-05-05 10:30:00.000000",
    "message": "[URGENT] Login button not working on mobile — needs immediate attention"
}
```

## Sample failure response

```json
{
    "error": "Title cannot be empty"
}
```

## Design decision

I kept the OOP classes in `issues/models.py` and the API logic in `issues/views.py`. This keeps the project easy to understand: the classes are responsible for data and validation, while the views are responsible for reading requests, saving JSON files, and returning responses.

## Postman screenshots

Add at least one screenshot of a successful request and one screenshot of a failed request here before submitting.
