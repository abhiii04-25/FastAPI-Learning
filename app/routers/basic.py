from fastapi import APIRouter

router = APIRouter(tags=["Basics"])


@router.get("/")
def greet():
    return {"message": "Hello world!"}


@router.get("/hello")
def say_hello():
    return {"message": "Hello, FastAPI!"}
