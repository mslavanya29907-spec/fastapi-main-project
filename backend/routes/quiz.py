from fastapi import APIRouter
from services.quizservices import generate_quiz

router = APIRouter()

@router.post("/quiz")
def generate_quiz_route(data: dict):
    return {"quiz": generate_quiz(data["topic"])}
