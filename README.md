# FastAPI CRUD Application — Students & Courses

## Overview
A simple CRUD REST API built with FastAPI and SQLite.  
Entities:
- Students
- Courses
- Enrollments (many-to-many)

Features:
- Create, Read, Update, Delete for Students and Courses
- Enroll a student in a course / Unenroll
- SQLite database (file: `./db.sqlite`)
- Interactive API docs with Swagger UI (FastAPI)

## Requirements
- Python 3.10+ recommended
- Install dependencies:
```bash
python -m venv .venv
source .venv/bin/activate    # macOS / Linux
.\.venv\Scripts\activate   # Windows (PowerShell)
pip install -r requirements.txt
```

## Run
```bash
# create the SQLite DB and start the server
uvicorn main:app --reload
```

By default it runs on `http://127.0.0.1:8000`. Visit:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints (summary)
- `GET /students` — list students
- `POST /students` — create student
- `GET /students/{id}` — get student
- `PUT /students/{id}` — update student
- `DELETE /students/{id}` — delete student
- `GET /courses` — list courses
- `POST /courses` — create course
- `GET /courses/{id}` — get course
- `PUT /courses/{id}` — update course
- `DELETE /courses/{id}` — delete course
- `POST /students/{student_id}/enroll/{course_id}` — enroll student
- `DELETE /students/{student_id}/enroll/{course_id}` — unenroll student

## Postman Collection
`postman_collection.json` included for easy import.

## Notes
- DB file `db.sqlite` will be created in the project folder automatically.
- The code is intentionally simple and suitable for learning and assignments.

