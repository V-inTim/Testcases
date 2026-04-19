import logging

from fastapi import Request
from fastapi.responses import JSONResponse

from app.exceptions import exceptions


logger = logging.getLogger('http_exception_handler')


async def http_exception_handler(
    request: Request,
    exc: exceptions,
):
    """Handler for custom API exceptions."""
    exc_name = type(exc).__name__
    logger.error(f'Exception: {exc_name} \n Detail: {exc.detail}')
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "message": exc.detail,
            "path": request.url.path,
            "status_code": exc.status_code,
        }
    )
