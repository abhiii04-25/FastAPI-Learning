from pydantic import BaseModel


# A normal dictionary does not validate the values against a schema.
bad_student = {
    "name": "John Doe",
    "age": "twenty",  # This should be an integer.
    "course": "Python",
    "email": "john.doe@example.com",
}

print("Normal dictionary:")
print(bad_student)


# BaseModel validates data using the declared type hints.
class SimpleStudent(BaseModel):
    name: str
    age: int
    course: str
    email: str


student = SimpleStudent(
    name="John Doe",
    age=20,
    course="Python",
    email="john.doe@example.com",
)

print("\nValidated Pydantic model:")
print(student)
print(student.name)
print(student.age)
