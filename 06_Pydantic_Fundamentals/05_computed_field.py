from pydantic import BaseModel, EmailStr, Field, computed_field


class Student(BaseModel):
    id: str
    name: str
    age: int = Field(gt=0, lt=100)
    course: str
    marks: float = Field(ge=0, le=100)
    email: EmailStr

    @computed_field
    @property
    def grade(self) -> str:
        """Calculate a grade from the student's marks."""
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        return "Fail"


student = Student(
    id="S001",
    name="John Doe",
    age=20,
    course="Python",
    marks=85.5,
    email="john.doe@example.com",
)

print("Student:", student.name)
print("Marks:", student.marks)
print("Calculated grade:", student.grade)
