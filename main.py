from fastapi import FastAPI

from app.routers import basic, filters, sorting, students

app = FastAPI(
    title="Student API",
    description="A Student Management API built while learning FastAPI",
    version="1.0.0",
)

# Register static student paths before /students/{student_id}.
app.include_router(basic.router)
app.include_router(filters.router)
app.include_router(sorting.router)
app.include_router(students.router)
