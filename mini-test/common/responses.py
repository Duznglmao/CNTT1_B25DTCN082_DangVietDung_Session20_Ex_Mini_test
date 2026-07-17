from pydantic import BaseModel
from typing import TypeVar, Generic, Any
from fastapi import Request

T = TypeVar("T")

 
class StandardResponse(BaseModel, Generic[T]):
    statusCode: int
    message: str
    error: Any | None = None
    data: T | None = None
    path: str


def success_response(
    request: Request,
    status_code: int,
    message: str,
    data: Any = None,
) -> StandardResponse:
    return StandardResponse(
        statusCode=status_code,
        message=message,
        error=None,
        data=data,
        path=request.url.path,
    )


def error_response(
    request: Request,
    status_code: int,
    message: str,
    error: Any,
) -> StandardResponse:
    return StandardResponse(
        statusCode=status_code,
        message=message,
        error=error,
        data=None,
        path=request.url.path,
    )
