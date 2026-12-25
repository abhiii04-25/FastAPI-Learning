from pydantic import BaseModel, EmailStr


class EmailStudent(BaseModel):
    name: str
    email: EmailStr


student = EmailStudent(
    name="John Doe",
    email="john.doe@example.com",
)

print(student.name)
print(student.email)

# Try an invalid email, such as "john123", to see a ValidationError.
