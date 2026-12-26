from pydantic import BaseModel, Field, computed_field


class Student(BaseModel):
    id: str
    name: str
    marks: float = Field(ge=0, le=100)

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


student = Student(
    id="S001",
    name="John Doe",
    marks=85.5,
)

# model_dump() converts the Pydantic model into a Python dictionary.
student_data = student.model_dump()

print("Complete dictionary:")
print(student_data)

print("\nAccessing individual values:")
print("Name:", student_data["name"])
print("Grade:", student_data["grade"])

# Computed fields are included in model_dump() by default.
