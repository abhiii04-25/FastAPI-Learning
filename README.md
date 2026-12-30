# FastAPI Learning

A hands-on repository for learning **FastAPI** through small examples and a Student Management API. The project is built step by step, with concepts, exercises, and practical examples added as they are learned.

See the [PostgreSQL Student API](07_PostgreSQL/) for CRUD operations, pagination and database setup.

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
│   ├── 04_field_validator.py
│   ├── 05_computed_field.py
│   ├── 06_model_dump.py
│   ├── 07_validate_json.py
│   └── student.json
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

The requirements include `pydantic[email]` for `EmailStr` validation.

## Run the API

From the repository root:

```powershell
uvicorn app.main:app --reload
```

Open the interactive API documentation:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Pydantic fundamentals

The `06_Pydantic_Fundamentals/` folder contains seven beginner-friendly examples that build on one another.

| File | Topic |
|---|---|
| `01_basemodel.py` | Creating models with `BaseModel` |
| `02_field_rules.py` | Field constraints and default values |
| `03_email_validation.py` | Validating email addresses with `EmailStr` |
| `04_field_validator.py` | Custom validation with `@field_validator` |
| `05_computed_field.py` | Calculating a grade with `@computed_field` |
| `06_model_dump.py` | Serializing a model into a Python dictionary |
| `07_validate_json.py` | Loading JSON records and validating them with Pydantic |
| `student.json` | Sample student records used by the JSON validation example |

Run an individual example from the repository root, for example:

```powershell
python 06_Pydantic_Fundamentals/01_basemodel.py
python 06_Pydantic_Fundamentals/07_validate_json.py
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
| Pydantic BaseModel and Field rules | Completed |
| Email validation and custom field validators | Completed |
| Computed fields and model serialization | Completed |
| Validating JSON data with Pydantic | Completed |
| POST, PUT, PATCH, DELETE | Next |
| CRUD and database integration | Planned |
| Error handling, testing, and authentication | Planned |
| Deployment | Planned |
| ML model prediction API | Future project |

## Useful resources

- [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Pydantic documentation](https://docs.pydantic.dev/)
- [Pydantic computed fields](https://docs.pydantic.dev/latest/concepts/fields/#the-computed_field-decorator)
- [Pydantic models and validation](https://docs.pydantic.dev/latest/concepts/models/)
- [HTTP status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)

## Notes

This is a learning repository. Examples are added progressively as each topic is learned and practiced. Try changing the inputs, triggering validation errors, and understanding why each result occurs instead of only copying the code.

 
## Streamlit Student Registry Dashboard

The repository also includes a Streamlit dashboard in `registry.py`. It is designed as a front desk for the Student API and includes:

- Student roster with search, course filtering, sorting, and pagination
- Student profile details with grade and class rank
- Create, update, and delete forms
- Class summary cards and grade insights
- API request activity log

### Run the dashboard

Start the FastAPI backend in one terminal:

```powershell
uvicorn app.main:app --reload
```

Install the dependencies (if you have not already):

```powershell
pip install -r requirements.txt
```

Start Streamlit in a second terminal:

```powershell
python -m streamlit run registry.py
```

The dashboard defaults to `http://127.0.0.1:8000` for the API base URL.

> **Integration status:** The dashboard was added as a separate frontend example. Its current request paths and expected response fields still need to be aligned with the Student API routes before all dashboard operations will work. In particular, the current API exposes student IDs as `student_id` and its CRUD routes differ from the paths used by the dashboard. Treat this as an integration task to complete next.
