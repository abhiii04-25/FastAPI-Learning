from fastapi import APIRouter, Query

from app.utils.data_loader import load_students

router = APIRouter(prefix="/students", tags=["Student Filters"])


@router.get("/filter")
def filter_students(
    course: str | None = None,
    min_age: int | None = Query(default=None, ge=0),
    max_age: int | None = Query(default=None, ge=0),
):
    """Filter students by course and/or an age range."""
    students = load_students()
    results = []

    for student_id, student in students.items():
        if course and student["course"].casefold() != course.casefold():
            continue
        if min_age is not None and student["age"] < min_age:
            continue
        if max_age is not None and student["age"] > max_age:
            continue
        results.append({"student_id": student_id, **student})

    return results
