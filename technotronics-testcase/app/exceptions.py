from typing import Union

from fastapi import HTTPException, status


class NotFoundHTTPException(HTTPException):
    """HTTP Exception for Not Found error."""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Object with this ID not found.",
        )


class AlreadyExistHTTPException(HTTPException):
    """HTTP Exception for Already Exist error."""
    def __init__(self, field: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Object with this {field} already exists.",
        )


class BatteryLimitExceededException(HTTPException):
    """HTTP Exception for Device Limit error."""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A maximum of 5 batteries can be connected to the device.",
        )


exceptions = Union[
    NotFoundHTTPException,
    AlreadyExistHTTPException,
    BatteryLimitExceededException
]
