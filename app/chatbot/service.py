import logging

import httpx

from app.chatbot.client import ChatbotClient
from app.chatbot.schemas import ChatResponse
from app.core.config import settings
from app.core.exceptions import ServiceUnavailableError

logger = logging.getLogger(__name__)


class ChatbotService:
    def __init__(self, client: ChatbotClient):
        self.client = client

    def ask(self, question: str) -> ChatResponse:
        if not settings.chatbot_api_key:
            raise ServiceUnavailableError("Chatbot is not configured (CHATBOT_API_KEY is empty)")

        try:
            data = self.client.ask(question)
        except httpx.HTTPStatusError as exc:
            logger.error("Chatbot API error %s: %s", exc.response.status_code, exc.response.text)
            raise ServiceUnavailableError("The support chatbot is unavailable, try again later")
        except httpx.HTTPError as exc:
            logger.error("Chatbot API unreachable: %s", exc)
            raise ServiceUnavailableError("The support chatbot is unavailable, try again later")

        if data.get("stop_reason") == "refusal":
            return ChatResponse(answer="Sorry, I can't help with that. Please contact SmartLogi support.")

        answer = "".join(
            block.get("text", "") for block in data.get("content", []) if block.get("type") == "text"
        ).strip()
        logger.info("Chatbot answered a question")
        return ChatResponse(answer=answer or "Sorry, I have no answer for that.")
