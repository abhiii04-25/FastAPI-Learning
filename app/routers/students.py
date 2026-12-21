from fastapi import APIRouter, HTTPException

from app.utils.data_loader import load_students

router = APIRouter(prefix="/students", tags=["Students"])


@router.get("/")
def get_all_students():
    """Return all students as a list, including each student ID."""
    students = load_students()
    return [
        {"student_id": student_id, **student}
        for student_id, student in students.items()
    ]


@router.get("/{student_id}")
def get_student(student_id: str):
    """Return one student by ID, for example S001."""
    students = load_students()
    student = students.get(student_id.upper())

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"student_id": student_id.upper(), **student}
