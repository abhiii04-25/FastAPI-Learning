"""Run with pgserver and httpx installed on Linux. Uses an isolated cluster."""

import os
from pathlib import Path
import tempfile
import pgserver
from fastapi.testclient import TestClient

folder = Path(tempfile.mkdtemp())
server = pgserver.get_server(folder)
os.environ["DATABASE_URL"] = server.get_uri()
from main import app

client = TestClient(app)
count = 0


def check(method, path, status=200, body=None):
    global count
    response = client.request(method, path, json=body)
    assert response.status_code == status, (path, response.text)
    count += 1
    return response.json() if path != "/docs" else response.text


check("GET", "/docs")
check("GET", "/openapi.json")
create = "/CreateStudent"
one = "/student/S001"
all_path = "/students"
data = dict(
    id="S001",
    name="asha test",
    age=21,
    course="Python",
    marks=90,
    email="one@example.com",
)
assert check("POST", create, 201, data)["grade"] == "+A"
check("POST", create, 400, data)
check("POST", create, 400, dict(data, id="S002"))
for i in [2, 3]:
    check(
        "POST",
        create,
        201,
        dict(
            data,
            id=f"S00{i}",
            age=20 + i,
            email=f"{i}@example.com",
            course="SQL" if i == 3 else "Python",
            marks=70,
        ),
    )
assert check("GET", one)["name"] == "Asha Test"
assert len(check("GET", all_path)["students"]) == 2
assert check("GET", "/students?course=pYthon")["total_students"] == 2
assert (
    check("GET", "/students?sort_by=marks&page=2&limit=1")["students"][0]["id"]
    == "S003"
)
assert check("GET", "/students?sort_by=age&order=desc")["students"][0]["id"] == "S003"
check("GET", "/students?sort_by=name")
for q, status in [
    ("sort_by=id", 400),
    ("order=bad", 400),
    ("page=0", 422),
    ("limit=101", 422),
]:
    check("GET", "/students?" + q, status)
for field, value in [("age", 0), ("email", "bad"), ("name", "123"), ("marks", 101)]:
    check("POST", create, 422, dict(data, **{field: value}))
for marks, grade in [(80, "A"), (70, "B"), (60, "C"), (59, "Fail")]:
    assert check("PUT", one, 200, {"marks": marks})["grade"] == grade
check("PATCH", one, 200, {"course": "Java"})
check("PUT", one, 400, {"email": "2@example.com", "marks": 35})
for change in [{}, {"marks": None}, {"id": "S009"}, {"mark": 10}]:
    check("PUT", one, 422, change)
saved = check("GET", one)
assert saved["marks"] == 59 and saved["course"] == "Java"
check("DELETE", one)
for method in ["GET", "DELETE", "PUT", "PATCH"]:
    check(method, one, 404, {"age": 20} if method in ["PUT", "PATCH"] else None)
print(count, "API checks passed")
