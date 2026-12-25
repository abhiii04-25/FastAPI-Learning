from pydantic import BaseModel, EmailStr, Field, field_validator


class Student(BaseModel):
    id: str = Field(
        ...,
        description="Student ID",
        examples=["S001"],
    )
    name: str = Field(
        ...,
        min_length=2,
        max_length=50,
        description="Student name",
    )
    age: int = Field(
        ...,
        gt=0,
        lt=100,
        description="Age must be between 1 and 99",
    )
    course: str = Field(
        ...,
        min_length=1,
        max_length=50,
    )
    marks: float = Field(
        ...,
        ge=0,
        lt=100,
    )
    email: EmailStr

    @field_validator("name")
    @classmethod
    def check_name(cls, value: str) -> str:
        # Allow alphabetic characters and spaces only.
        if not all(character.isalpha() or character.isspace() for character in value):
            raise ValueError("Name must contain only alphabets and spaces")

        return value


student = Student(
    id="S001",
    name="John Doe",
    age=20,
    course="Python",
    marks=85.5,
    email="john.doe@example.com",
)

print(student.id)
print(student.name)
print(student.age)
print(student.course)
print(student.marks)
print(student.email)
