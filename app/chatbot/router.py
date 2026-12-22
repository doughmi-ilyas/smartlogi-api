from fastapi import APIRouter, Depends

from app.chatbot.client import ChatbotClient
from app.chatbot.schemas import ChatRequest, ChatResponse
from app.chatbot.service import ChatbotService

router = APIRouter(prefix="/chatbot", tags=["Support chatbot"])


def get_chatbot_service() -> ChatbotService:
    return ChatbotService(ChatbotClient())


@router.post("/ask", response_model=ChatResponse)
def ask_chatbot(data: ChatRequest, service: ChatbotService = Depends(get_chatbot_service)):
    return service.ask(data.question)
