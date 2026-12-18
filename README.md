# ⚡ FastAPI Learning

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Learning-009688?logo=fastapi&logoColor=white)
![Status](https://img.shields.io/badge/status-in%20progress-orange)
![License](https://img.shields.io/badge/license-MIT-green)

A hands-on learning repository for **FastAPI**, built step by step with concepts, runnable examples, exercises, and mini-projects. The goal is simple: go from "Hello, World" to a deployed, tested, database-backed API.

---

## 📑 Table of Contents

- [What You Will Learn](#-what-you-will-learn)
- [Roadmap](#-roadmap)
- [Repository Structure](#-repository-structure)
- [Requirements](#-requirements)
- [Setup](#-setup)
- [Run the First API](#-run-the-first-api)
- [Your First Endpoint](#-your-first-endpoint)
- [How to Learn with This Repository](#-how-to-learn-with-this-repository)
- [Mini-Projects](#-mini-projects)
- [Progress Tracker](#-progress-tracker)
- [Troubleshooting](#-troubleshooting)
- [Git Workflow and Commit Messages](#-git-workflow-and-commit-messages)
- [Learning Resources](#-learning-resources)

---

## 🎯 What You Will Learn

By the end of this repository you should be able to:

- Build REST APIs with FastAPI using routes, path/query parameters, and request bodies
- Validate data and shape responses with Pydantic models
- Implement full CRUD operations backed by a SQLite database via SQLAlchemy
- Handle errors and return correct HTTP status codes
- Secure endpoints with authentication and authorization
- Add middleware and CORS, write automated tests, and deploy your API
- Serve a trained machine learning model through an API endpoint

---

## 🗺️ Roadmap

| #  | Topic                                          | Status     |
|----|------------------------------------------------|------------|
| 01 | FastAPI introduction and setup                 | 🟡 Started |
| 02 | Routing and endpoints                          | ⚪ Planned |
| 03 | HTTP methods (GET, POST, PUT, PATCH, DELETE)   | ⚪ Planned |
| 04 | Path and query parameters                      | ⚪ Planned |
| 05 | Request bodies and response models             | ⚪ Planned |
| 06 | Pydantic models and validation                 | ⚪ Planned |
| 07 | CRUD operations                                | ⚪ Planned |
| 08 | Database integration (SQLite + SQLAlchemy)     | ⚪ Planned |
| 09 | Error handling and status codes                | ⚪ Planned |
| 10 | Authentication and authorization               | ⚪ Planned |
| 11 | Middleware and CORS                            | ⚪ Planned |
| 12 | Testing APIs                                   | ⚪ Planned |
| 13 | Deployment                                     | ⚪ Planned |
| 14 | Capstone project                               | ⚪ Planned |

**Legend:** 🟢 Done · 🟡 Started · ⚪ Planned

---

## 📁 Repository Structure

Each topic lives in its own folder and follows the same layout:

```text
fastapi-learning/
├── 01_FastAPI_Introduction/
│   ├── README.md        # Concept notes, key ideas, run instructions
│   ├── main.py          # Small, focused example
│   └── exercises.md     # Practice tasks (try before looking at solutions)
├── 02_Routing_and_Endpoints/
│   └── ...
├── projects/            # Mini-projects (Task Manager, Student Records, ML API)
├── requirements.txt
├── .gitignore
└── README.md
```

Each topic folder contains:

| File          | Purpose                                              |
|---------------|------------------------------------------------------|
| `README.md`   | Concept notes, key ideas, and how to run the example |
| `*.py`        | Small, focused, runnable examples                    |
| `exercises.md`| Practice tasks to attempt on your own                |

---

## ✅ Requirements

- Python **3.10+**
- Basic Python knowledge (functions, classes, type hints, dictionaries)
- VS Code (or another Python editor)
- Postman, `curl`, or the built-in interactive API docs for testing

---

## 🛠️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/abhiii04-25/<repo-name>.git
cd <repo-name>
```

### 2. Create and activate a virtual environment

**Windows (PowerShell)**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, either use Command Prompt:

```bat
.venv\Scripts\activate.bat
```

or allow scripts for the current session only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Starter `requirements.txt`

If you do not have one yet, create it with:

```text
fastapi[standard]
```

This installs FastAPI, Uvicorn, and the `fastapi` CLI. Later topics will add:

```text
sqlalchemy
pytest
httpx
python-jose[cryptography]
passlib[bcrypt]
```

---

## 🚀 Run the First API

From the **repository root**:

```bash
uvicorn main:app --reload --app-dir 01_FastAPI_Introduction
```

Or, from inside the topic folder:

```bash
cd 01_FastAPI_Introduction
uvicorn main:app --reload
```

With the FastAPI CLI (installed via `fastapi[standard]`):

```bash
fastapi dev 01_FastAPI_Introduction/main.py
```

Then open:

| What              | URL                              |
|-------------------|----------------------------------|
| API root          | http://127.0.0.1:8000/           |
| Swagger UI (docs) | http://127.0.0.1:8000/docs       |
| ReDoc             | http://127.0.0.1:8000/redoc      |
| OpenAPI schema    | http://127.0.0.1:8000/openapi.json |

> **Why `--app-dir`?** Folder names that start with a number (like `01_FastAPI_Introduction`) are awkward to use as Python module paths. Pointing Uvicorn at the folder with `--app-dir` avoids the issue.

---

## 👋 Your First Endpoint

A minimal `main.py` to start experimenting with:

```python
from fastapi import FastAPI

app = FastAPI(title="FastAPI Learning", version="0.1.0")


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```

Try it:

```bash
curl http://127.0.0.1:8000/
curl "http://127.0.0.1:8000/items/42?q=hello"
```

Then open `/docs` and call the same endpoints from the browser. Notice how `item_id: int` is validated automatically: try `/items/abc` and read the error.

---

## 🧠 How to Learn with This Repository

1. **Read** the topic's `README.md` to understand the concept.
2. **Run** the example yourself.
3. **Change** the code and observe how the response changes.
4. **Break** it on purpose (wrong types, missing fields) and read the error messages.
5. **Complete** `exercises.md` without copying a solution.
6. **Commit** your progress with a meaningful message.

> Prefer understanding and modifying each example over copying code without testing it.

---

## 🏗️ Mini-Projects

| Project                  | Skills practiced                                           | Related topics |
|--------------------------|------------------------------------------------------------|----------------|
| **Task Manager API**     | CRUD endpoints, Pydantic models, status codes              | 03–07, 09      |
| **Student Records API**  | Request validation, SQLite + SQLAlchemy persistence        | 05–08          |
| **AI Model Prediction API** | Loading a trained ML model, prediction endpoint, input validation | 05, 06, 13 |

Capstone idea: combine these into one authenticated, tested, and deployed API.

---

## 📈 Progress Tracker

**Getting started**
- [ ] Install Python and create a virtual environment
- [ ] Run the first API
- [ ] Explore `/docs` and `/redoc`
- [ ] Complete the introduction exercises

**Projects**
- [ ] Build the Task Manager API
- [ ] Build the Student Records API
- [ ] Build the AI Model Prediction API
- [ ] Finish the capstone project

---

## 🧯 Troubleshooting

| Problem | Fix |
|---------|-----|
| `uvicorn` is not recognized | Activate the virtual environment, then run `pip install "fastapi[standard]"`. Or use `python -m uvicorn ...` |
| PowerShell blocks `Activate.ps1` | Use Command Prompt, or run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` |
| `Error loading ASGI app. Could not import module "main"` | Run the command from the correct folder, or add `--app-dir <folder>` |
| `Address already in use` (port 8000) | Use another port: `uvicorn main:app --reload --port 8001` |
| Changes are not showing up | Make sure you started the server with `--reload` and saved the file |
| `422 Unprocessable Entity` | The request data failed validation. Read the `detail` field in the response to see which field is wrong |

---

## 🔀 Git Workflow and Commit Messages

Commit small and often. A good pattern is `type: short description`:

```text
docs: add FastAPI learning roadmap
feat: add first FastAPI endpoint
feat: demonstrate query parameters
practice: complete Pydantic validation exercises
fix: correct path parameter type in items route
refactor: split routes into a separate router
test: add tests for task creation
```

Make sure `.gitignore` includes:

```text
.venv/
__pycache__/
*.pyc
.env
*.db
```

---

## 📚 Learning Resources

- [FastAPI official tutorial](https://fastapi.tiangolo.com/tutorial/)
- [FastAPI documentation](https://fastapi.tiangolo.com/)
- [Pydantic documentation](https://docs.pydantic.dev/)
- [SQLAlchemy documentation](https://docs.sqlalchemy.org/)
- [Starlette documentation](https://www.starlette.io/) (the framework FastAPI is built on)
- [HTTP status codes reference (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)

---

## 📝 Note

This is a learning repository. Examples will grow as each topic is completed. If you spot a mistake or have a better explanation, feel free to open an issue or pull request.

⭐ If this repository helps you, consider giving it a star.
