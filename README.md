# FastAPI Learning

A hands-on repository for learning **FastAPI** through small examples and a Student Management API. The project is built step by step; completed topics and future topics are tracked separately.

## Current project: Student API

The current API demonstrates:
- Basic routes with `APIRouter`
- Reading student records from a JSON file
- Listing all students and retrieving one student by ID
- Filtering students by course and age
- Sorting students by name, age, course, or marks
- HTTP errors for unknown student IDs and invalid sorting options

## Repository structure

```text
FastAPI-Learning/
├── app/
│   ├── __init__.py
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── basic.py
│   │   ├── students.py
│   │   ├── filters.py
│   │   └── sorting.py
│   └── utils/
│       ├── __init__.py
│       └── data_loader.py
├── students.json
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup (Windows PowerShell)

```powershell
git clone https://github.com/abhiii04-25/FastAPI-Learning.git
cd FastAPI-Learning

py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the API

From the repository root:

```powershell
uvicorn main:app --reload
```

Open the interactive API documentation at:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Basic welcome response |
| GET | `/hello` | Hello FastAPI response |
| GET | `/students/` | List all students |
| GET | `/students/{student_id}` | Get one student, e.g. `S001` |
| GET | `/students/filter?course=Data%20Science` | Filter by course |
| GET | `/students/filter?min_age=20&max_age=25` | Filter by age range |
| GET | `/students/sort?sort_by=marks&order=desc` | Sort student records |

Supported sort fields: `name`, `age`, `course`, `marks`.
Supported sort orders: `asc`, `desc`.

## Learning roadmap

| Topic | Status |
|---|---|
| FastAPI setup and first routes | Started |
| Routers and modular project structure | Practicing |
| Path and query parameters | Practicing |
| Filtering and sorting | Practicing |
| Pydantic models and validation | Next |
| POST, PUT, PATCH, DELETE | Planned |
| CRUD and database integration | Planned |
| Error handling and status codes | Planned |
| Testing, authentication, and deployment | Planned |
| ML model prediction API | Future project |

## Useful resources

- [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Pydantic documentation](https://docs.pydantic.dev/)
- [HTTP status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)

## Notes

This is a learning repository. Examples will be added as each topic is learned and practiced. Prefer experimenting with the code and understanding each response over copying solutions.
