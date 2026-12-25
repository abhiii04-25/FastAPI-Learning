from pydantic import BaseModel, Field


class RulesStudent(BaseModel):
    name: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Name cannot be empty",
    )
    age: int = Field(
        ...,
        gt=0,
        lt=100,
        description="Age must be between 1 and 99",
    )
    marks: float = Field(
        ...,
        gt=0,
        lt=100,
        description="Marks must be greater than 0 and less than 100",
    )
    course: str = "Python"
    email: str | None = None


student = RulesStudent(
    name="John Doe",
    age=20,
    marks=85.5,
)

print(student.name)
print(student.age)
print(student.marks)
print(student.course)
print(student.email)
