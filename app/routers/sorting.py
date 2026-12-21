from fastapi import APIRouter, HTTPException, Query

from app.utils.data_loader import load_students

router = APIRouter(prefix="/students", tags=["Student Sorting"])
SORT_FIELDS = {"name", "age", "course", "marks"}
SORT_ORDERS = {"asc", "desc"}


@router.get("/sort")
def sort_students(
    sort_by: str = Query(default="name"),
    order: str = Query(default="asc"),
):
    """Sort students by a supported field in ascending or descending order."""
    sort_by = sort_by.casefold()
    order = order.casefold()

    if sort_by not in SORT_FIELDS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid sort field. Choose from: {sorted(SORT_FIELDS)}",
        )

    if order not in SORT_ORDERS:
        raise HTTPException(
            status_code=400,
            detail="Invalid order. Choose 'asc' or 'desc'.",
        )

    students = load_students()
    results = [
        {"student_id": student_id, **student}
        for student_id, student in students.items()
    ]
    return sorted(results, key=lambda student: student[sort_by], reverse=order == "desc")
