# DevTrack

A minimal backend API for tracking engineering issues (bugs, priorities, status), similar to a stripped-down GitHub Issues. Built with Django.

## How to run the project

1. Clone the repository and enter the project folder:
   ```bash
   git clone <your-repo-url>
   cd Dev-Track
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the development server:
   ```bash
   python manage.py runserver
   ```

   The API will be available at `http://127.0.0.1:8000/`.

## Endpoints

### Reporters

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/reporters/` | Create a new reporter. Body: `{ "id", "name", "email", "team" }` |
| `GET` | `/api/reporters/` | Get all reporters |
| `GET` | `/api/reporters/?id=1` | Get a single reporter by ID |

### Issues

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/issues/` | Create a new issue. Body: `{ "id", "title", "description", "status", "priority", "reporter_id" }` |
| `GET` | `/api/issues/` | Get all issues |
| `GET` | `/api/issues/?id=1` | Get a single issue by ID |
| `GET` | `/api/issues/?status=open` | Get all issues filtered by status |

## Sample request / response

**POST /api/issues/**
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

**201 Created**
```json
{
  "id": 1,
  "title": "Login button not working on mobile",
  "description": "Users on iOS 17 cannot tap the login button",
  "status": "open",
  "priority": "critical",
  "reporter_id": 1,
  "message": "[URGENT] Login button not working on mobile — needs immediate attention"
}
```

**400 Bad Request** (validation failure)
```json
{ "error": "Title cannot be empty" }
```

**404 Not Found**
```json
{ "error": "Issue not found" }
```

## Data storage

Data is stored in two JSON files: `reporters.json` and `issues.json`.

## Design decision

I used an abstract base class `BaseEntity` with concrete `Reporter` and `Issue` subclasses, plus `CriticalIssue` and `LowPriorityIssue` subclasses that override `describe()`. This keeps validation and serialisation logic in one place (`BaseEntity.validate()` / `to_dict()`) while letting priority-specific messaging vary through method inheritance — so the view can instantiate the right issue subclass based on priority and include `describe()` in the response without duplicating validation code.
