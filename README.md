# FastAPI Learning

A hands-on repository for learning **FastAPI** through small examples and a Student Management API. The project is built step by step, with concepts, exercises, and practical examples added as they are learned.

## Current project: Student API

The API demonstrates:
- Basic routes with `APIRouter`
- Reading student records from a JSON file
- Listing students and retrieving one student by ID
- Filtering and sorting student records
- HTTP errors for unknown student IDs and invalid sorting options

## Repository structure

```text
FastAPI-Learning/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── data/
│   │   └── students.json
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── basic.py
│   │   ├── students.py
│   │   ├── filters.py
│   │   └── sorting.py
│   └── utils/
│       ├── __init__.py
│       └── data_loader.py
├── 06_Pydantic_Fundamentals/
│   ├── 01_basemodel.py
│   ├── 02_field_rules.py
│   ├── 03_email_validation.py
│   └── 04_field_validator.py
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
uvicorn app.main:app --reload
```

Open the interactive API documentation:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Pydantic fundamentals

The `06_Pydantic_Fundamentals/` folder contains beginner-friendly examples that build on one another.

| File | Topic |
|---|---|
| `01_basemodel.py` | Creating models with `BaseModel` |
| `02_field_rules.py` | Field constraints and default values |
| `03_email_validation.py` | Validating email addresses with `EmailStr` |
| `04_field_validator.py` | Custom validation with `@field_validator` |
| `05_computed_field.py` | Derived fields with `@computed_field` |
| `06_model_dump.py` | Converting models to dictionaries |
| `07_validate_json.py` | Validating records loaded from JSON |

Run an individual example from the repository root, for example:

```powershell
python 06_Pydantic_Fundamentals/01_basemodel.py
```

## Student API endpoints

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
| FastAPI setup and first routes | Practicing |
| Routers and modular project structure | Practicing |
| Path and query parameters | Practicing |
| Filtering and sorting | Practicing |
| Pydantic BaseModel and Field rules | Added |
| Email validation and custom field validators | Added |
| Computed fields and model serialization | Next |
| Validating JSON data with Pydantic | Planned |
| POST, PUT, PATCH, DELETE | Planned |
| CRUD and database integration | Planned |
| Error handling, testing, and authentication | Planned |
| Deployment | Planned |
| ML model prediction API | Future project |

## Useful resources

- [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Pydantic documentation](https://docs.pydantic.dev/)
- [HTTP status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)

## Notes

This is a learning repository. Examples are added progressively as each topic is learned and practiced. Try changing the inputs, triggering validation errors, and understanding why each result occurs instead of only copying the code.
