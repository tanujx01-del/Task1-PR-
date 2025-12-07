# Task 1 – Comments CRUD API (Flask + React Template)

## Overview

This project implements clean CRUD APIs for comments under tasks, following Flask best practices and clean architecture principles.

## Project Structure

```
Task1/
├── backend/
│   ├── app/
│   │   ├── __init__.py          # Flask app factory
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── task.py          # Task model
│   │   │   └── comment.py       # Comment model
│   │   └── blueprints/
│   │       ├── __init__.py
│   │       └── comments.py      # Comments API routes
│   ├── tests/
│   │   ├── __init__.py
│   │   └── test_comments.py     # Test cases
│   ├── conftest.py              # Pytest fixtures
│   ├── run.py                   # Entry point
│   ├── requirements.txt         # Dependencies
│   └── README.md
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks/<task_id>/comments` | Get all comments for a task |
| POST | `/api/tasks/<task_id>/comments` | Create a new comment |
| PUT | `/api/tasks/<task_id>/comments/<id>` | Update a comment |
| DELETE | `/api/tasks/<task_id>/comments/<id>` | Delete a comment |

## Models

### Task
- `id` (Integer, Primary Key)
- `title` (String, Required)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### Comment
- `id` (Integer, Primary Key)
- `task_id` (Integer, Required, Indexed)
- `text` (String, Required, Max 500 chars)
- `created_at` (DateTime)
- `updated_at` (DateTime)

## Installation & Setup

### Backend

```bash
cd backend
pip install -r requirements.txt
```

### Run the Server

```bash
cd backend
flask run
```

The server will start on `http://localhost:5000`

### Run Tests

```bash
cd backend
pytest -q
```

## API Examples

### Create a Comment
```bash
curl -X POST http://localhost:5000/api/tasks/1/comments \
  -H "Content-Type: application/json" \
  -d '{"text": "This is a comment"}'
```

### List Comments
```bash
curl http://localhost:5000/api/tasks/1/comments
```

### Update a Comment
```bash
curl -X PUT http://localhost:5000/api/tasks/1/comments/1 \
  -H "Content-Type: application/json" \
  -d '{"text": "Updated comment"}'
```

### Delete a Comment
```bash
curl -X DELETE http://localhost:5000/api/tasks/1/comments/1
```

## Features

- ✅ Modular Flask blueprints
- ✅ SQLAlchemy ORM with proper relationships
- ✅ RESTful API design
- ✅ Input validation
- ✅ Proper HTTP status codes (201, 200, 204, 400, 404)
- ✅ Comprehensive test coverage
- ✅ Clean code structure following Flask conventions

## Testing

All test cases are included in `tests/test_comments.py`:
- `test_create_comment` - Verify comment creation with 201 status
- `test_list_comments` - Verify listing comments for a task
- `test_update_comment` - Verify comment updates
- `test_delete_comment` - Verify comment deletion with 204 status

Run tests with:
```bash
pytest -q
```

## Notes

- Comments are validated to ensure `text` is not empty
- Text is stripped of leading/trailing whitespace
- Timestamps are returned in ISO 8601 format with 'Z' suffix
- All timestamps use UTC
