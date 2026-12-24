from typing import Any, List, Optional

from pydantic import BaseModel, EmailStr, Field, field_validator


class ErrorResponse(BaseModel):
    status_code: int
    error_type: str
    message: str
    details: Optional[Any] = None


class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    age: int = Field(..., gt=18)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if not any(char.isdigit() for char in value):
            raise ValueError("ароль должен содержать хотя бы одну цифру")
        if not any(not char.isalnum() and not char.isspace() for char in value):
            raise ValueError("ароль должен содержать специальный символ")
        return value


class ValidationErrorDetail(BaseModel):
    field: str
    message: str
    code: str


class ProblemDetails(BaseModel):
    type: str = "https://example.com/problems/validation-error"
    title: str = "Validation Error"
    status: int = 422
    detail: str = "The request body failed validation."
    instance: str
    errors: Optional[List[ValidationErrorDetail]] = None
