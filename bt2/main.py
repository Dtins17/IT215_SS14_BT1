from fastapi import FastAPI

from app.database import engine, Base
from app.models.student import Student
from app.routers.student import router as student_router

app = FastAPI(title="Student Management API")

Base.metadata.create_all(bind=engine)

app.include_router(student_router)
