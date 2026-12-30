# Student API
From the repository root, run `cd 07_PostgreSQL`. Copy `.env.example` to `.env` if needed and replace the placeholder. This lesson uses SQLAlchemy 2.1 and Psycopg 3. The sample JSON uses fictional names and example.com addresses.

Use Python 3.11 or later. Put main.py and requirements.txt beside your local .env with DATABASE_URL set to a PostgreSQL URL. Keep .env private. PostgreSQL must be running and the database must exist. Startup creates student_records if missing. It does not migrate existing tables or import students.json.

In PowerShell run

    python -m pip install -r requirements.txt
    python -m uvicorn main:app --reload

Open http://127.0.0.1:8000/docs. Create a student with POST /CreateStudent using an unused ID and email.

    {"id":"S101","name":"Sam Lee","age":20,"marks":85,"email":"sam101@example.com","course":"Python"}

Try GET /students?course=Python&sort_by=marks&order=desc&page=1&limit=2.
The list now returns page, limit, total_students and students. The default page contains up to two records.
GET /student/S101 reads one record. PUT and PATCH /student/S101 accept partial changes such as {"marks":95}. Omit unchanged values. IDs are fixed. DELETE /student/S101 removes the record.

For isolated tests on Linux, install the requirements plus pgserver and httpx and run python check_api.py. The test script supplies its own database URL.
