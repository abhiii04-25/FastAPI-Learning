
from fastapi import FastAPI

from app.routers import basic, students, filters, sorting

app = FastAPI(
    title="Student API",
    description="A Student Management API built while learning FastAPI",
    version="1.0.0"
)

# Register all routers
app.include_router(basic.router)
app.include_router(students.router)
app.include_router(filters.router)
app.include_router(sorting.router)
