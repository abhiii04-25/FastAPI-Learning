import json
from pathlib import Path

from pydantic import BaseModel, EmailStr, Field, ValidationError, computed_field, field_validator


class Student(BaseModel):
    id: str
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(gt=0, lt=100)
    course: str = Field(min_length=1, max_length=50)
    marks: float = Field(ge=0, le=100)
    email: EmailStr

    @field_validator("name")
    @classmethod
    def check_name(cls, value: str) -> str:
        if not all(character.isalpha() or character.isspace() for character in value):
            raise ValueError("Name must contain only alphabets and spaces")
        return value

    @computed_field
    @property
    def grade(self) -> str:
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        return "Fail"


# Build the path relative to this Python file so the script works
# even when it is launched from the repository root.
json_path = Path(__file__).resolve().parent / "student.json"

with json_path.open("r", encoding="utf-8") as file:
    raw_students = json.load(file)

for student_id, student_info in raw_students.items():
    try:
        # The dictionary key supplies the ID; student_info contains the other fields.
        student = Student(id=student_id, **student_info)

        print(
            f"{student.id} | {student.name} | {student.age} | "
            f"{student.course} | {student.marks} | "
            f"{student.email} | Grade: {student.grade}"
        )

    except ValidationError as error:
        print(f"Invalid student record: {student_id}")
        print(error)
