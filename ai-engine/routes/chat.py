from fastapi import APIRouter
from models.schema import Query
from services.ai_service import generate_response

router = APIRouter()

@router.post("/chat")
def chat(query: Query):
    print("DATA RECEIVED:", query.data)  # 👈 DEBUG
    return generate_response(query)