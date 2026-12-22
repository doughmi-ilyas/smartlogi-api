import httpx

from app.core.config import settings

SYSTEM_PROMPT = """You are the customer support assistant of SmartLogi, a parcel delivery company in Morocco.
Answer senders and recipients briefly and politely, in the language of the question.

How the service works:
- A sender creates a delivery request; the parcel gets an id that the recipient uses to follow it.
- A logistics manager assigns each parcel to a courier based on the delivery zone.
- Parcel statuses, in order: CREATED (request registered), COLLECTED (picked up from the sender),
  IN_STOCK (at our warehouse), IN_TRANSIT (on the way to the recipient), DELIVERED (handed over).
- Priorities: LOW, NORMAL, HIGH.
- To follow a parcel, use its id: GET /parcels/{id} and its history at GET /parcels/{id}/history.

You cannot see real parcel data. If someone asks about a specific parcel, tell them to check its
status with the parcel id. If you do not know, say so and suggest contacting SmartLogi support."""


class ChatbotClient:
    """Calls the deployed model through its REST API with httpx."""

    def ask(self, question: str) -> dict:
        response = httpx.post(
            settings.chatbot_api_url,
            headers={
                "x-api-key": settings.chatbot_api_key,
                "anthropic-version": "2023-06-01",
                "anthropic-beta": "server-side-fallback-2026-07-01",
                "content-type": "application/json",
            },
            json={
                "model": settings.chatbot_model,
                "max_tokens": 2048,
                "system": SYSTEM_PROMPT,
                "messages": [{"role": "user", "content": question}],
                "output_config": {"effort": "low"},
                # if the model declines, the API retries on a fallback model
                "fallbacks": "default",
            },
            timeout=settings.chatbot_timeout,
        )
        response.raise_for_status()
        return response.json()
