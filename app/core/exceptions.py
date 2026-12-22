import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

logger = logging.getLogger(__name__)


class NotFoundError(Exception):
    def __init__(self, entity: str, entity_id: int):
        self.message = f"{entity} with id {entity_id} not found"
        super().__init__(self.message)


class BusinessError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class ServiceUnavailableError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(NotFoundError)
    async def not_found_handler(request: Request, exc: NotFoundError):
        return JSONResponse(status_code=404, content={"error": "Not Found", "detail": exc.message})

    @app.exception_handler(BusinessError)
    async def business_handler(request: Request, exc: BusinessError):
        return JSONResponse(status_code=400, content={"error": "Bad Request", "detail": exc.message})

    @app.exception_handler(ServiceUnavailableError)
    async def unavailable_handler(request: Request, exc: ServiceUnavailableError):
        return JSONResponse(
            status_code=503, content={"error": "Service Unavailable", "detail": exc.message}
        )

    @app.exception_handler(IntegrityError)
    async def integrity_handler(request: Request, exc: IntegrityError):
        logger.warning("Integrity error: %s", exc.orig)
        return JSONResponse(
            status_code=400,
            content={
                "error": "Bad Request",
                "detail": "Invalid data: a linked record does not exist or is still in use",
            },
        )
