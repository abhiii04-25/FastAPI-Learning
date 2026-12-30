import os

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Path, Query
from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    computed_field,
    field_validator,
)
from sqlalchemy import Column, Integer, String, create_engine, func, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

# Load the connection string from .env

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# Connect to PostgreSQL
if not DATABASE_URL:
    raise RuntimeError("Set DATABASE_URL in .env")
engine = create_engine(DATABASE_URL)
with engine.connect() as conn:
    version = conn.execute(text("SELECT version()")).scalar()
    print(f"Connected to {version}")

# Part 3:Create a sessionLocal and Base
SessionLocal = sessionmaker(bind=engine)


# Part 4:Create a studentdb table
class Base(DeclarativeBase):
    pass


class StudentDB(Base):
    __tablename__ = "student_records"
    id = Column(String, primary_key=True)
    name = Column(String(50), nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String(50), nullable=False)
    marks = Column(Integer, nullable=False)
    email = Column(String, unique=True, nullable=False)


# bind=engine -> every session travels to this road
Base.metadata.create_all(bind=engine)
print("Table ready...")

# Part 5:Pydantic schemas for input(Studentcreate,StudentUpdate)


class StudentCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    id: str = Field(..., min_length=1, examples=["S001"])
    name: str = Field(..., min_length=2, max_length=50)
    age: int = Field(..., gt=0, le=100)
    email: EmailStr
    course: str = Field(..., min_length=1, max_length=50)
    marks: int = Field(..., ge=0, le=100)

    @field_validator("name")
    @classmethod
    def check_name(cls, value):
        if value is None:
            return value
        if not value.replace(" ", "").isalpha():
            raise ValueError("Name must contain only words and spaces")
        return value.title()


class StudentUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    id: str | None = Field(None, examples=["S001"])
    name: str | None = Field(None, min_length=2, max_length=50)
    age: int | None = Field(None, gt=0, le=100)
    email: EmailStr | None = None
    course: str | None = Field(None, min_length=1, max_length=50)
    marks: int | None = Field(None, ge=0, le=100)

    @field_validator("name")
    @classmethod
    def check_name(cls, value):
        if value is None:
            return value
        if not value.replace(" ", "").isalpha():
            raise ValueError("Name must contain only words and spaces")
        return value.title()


# Part 6:Pydantic schema for output
class StudentResponse(StudentCreate):
    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def grade(self) -> str:
        if self.marks >= 90:
            return "+A"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        else:
            return "Fail"


# Part 7:get_db
def get_db():
    db = SessionLocal()
    try:
        yield db

    finally:
        db.close()


# Part 8:Create a FastAPI App
app = FastAPI()


def save_student(db: Session, student: StudentDB):
    try:
        db.commit()

    except IntegrityError as exc:
        db.rollback()

        if (
            getattr(exc.orig, "sqlstate", None) or getattr(exc.orig, "pgcode", None)
        ) == "23505":
            raise HTTPException(
                status_code=400, detail="Email or student ID already exists"
            ) from exc

        raise

    db.refresh(student)
    return student


# Part 9:GET one student
@app.get("/student/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: str = Path(..., description="The id of the student"),
    db: Session = Depends(get_db),
):
    student = db.get(StudentDB, student_id)
    if student is None:
        raise HTTPException(
            status_code=404, detail=f"Student with ID '{student_id}' Not found"
        )

    return student


# Part 10:POST


@app.post("/CreateStudent", response_model=StudentResponse, status_code=201)
def create_student(new_student: StudentCreate, db: Session = Depends(get_db)):
    if db.get(StudentDB, new_student.id) is not None:
        raise HTTPException(
            status_code=400, detail=f"Student with ID '{new_student.id}' already exists"
        )

    student = StudentDB(**new_student.model_dump())
    db.add(student)

    return save_student(db, student)


# Part 11:PUT -update an existing student(partial update allowed)
@app.patch("/student/{student_id}", response_model=StudentResponse)
@app.put("/student/{student_id}", response_model=StudentResponse)
def update_student(
    student_update: StudentUpdate,
    db: Session = Depends(get_db),
    student_id: str = Path(..., description="The id of the student"),
):

    student = db.get(StudentDB, student_id)
    if student is None:
        raise HTTPException(
            status_code=404,
            detail=f"the student with the ID'{student_id}'does not exists",
        )

    changes = student_update.model_dump(exclude_unset=True)

    if changes.pop("id", student_id) != student_id:
        raise HTTPException(422, "Student ID cannot be changed")
    if not changes or None in changes.values():
        raise HTTPException(422, "Provide at least one change and omit null values")
    for key, value in changes.items():
        setattr(student, key, value)

    return save_student(db, student)


# Part 12:DELETE -remove a student
@app.delete("/student/{student_id}")
def delete_student(
    student_id: str = Path(..., description="The id of the student"),
    db: Session = Depends(get_db),
):
    student = db.get(StudentDB, student_id)
    if student is None:
        raise HTTPException(
            status_code=404, detail=f"Student with ID '{student_id}' Not found"
        )

    db.delete(student)
    db.commit()
    return {"message": f"Student with ID '{student_id}' deleted successfully"}


# Part 13: GET all students (filter + sort + paginate)

SORT_FIELDS = ["marks", "age", "name"]
SORT_ORDER = ["asc", "desc"]


class StudentPage(BaseModel):
    page: int
    limit: int
    total_students: int
    students: list[StudentResponse]


@app.get("/students", response_model=StudentPage, tags=["GET ROUTE"])
def get_all(
    course: str | None = Query(
        None, description="show only students in this course", examples=["Python"]
    ),
    sort_by: str | None = Query(None, description="Sort by marks, age or name"),
    order: str = Query("asc", description="asc or desc", examples=["desc"]),
    page: int = Query(1, ge=1, description="Which page you want (start from 1)"),
    limit: int = Query(
        2, ge=1, le=100, description="How many students on one page (1 to 100)"
    ),
    db: Session = Depends(get_db),
):
    if sort_by is not None and sort_by not in SORT_FIELDS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid sort_by '{sort_by}', Choose from {SORT_FIELDS}",
        )

    if order not in SORT_ORDER:
        raise HTTPException(
            status_code=400, detail=f"Invalid order '{order}', Choose from {SORT_ORDER}"
        )

    query = db.query(StudentDB)  # SELECT * FROM student_records

    if course:  # WHERE -> SELECT * FROM student_records WHERE course == "Python";
        query = query.filter(func.lower(StudentDB.course) == course.lower())

    total_students = query.count()

    if sort_by:
        column = getattr(StudentDB, sort_by)  # "marks" -> StudentDB.marks

        if order == "desc":
            query = query.order_by(column.desc())
        else:
            query = query.order_by(column.asc())

    query = query.order_by(StudentDB.id)  # Fixed Order, so pages never repeat a student

    start = (page - 1) * limit  # page=2,limit=2 -> start = 2
    students = query.offset(start).limit(limit).all()

    return {
        "page": page,
        "limit": limit,
        "total_students": total_students,
        "students": students,
    }
