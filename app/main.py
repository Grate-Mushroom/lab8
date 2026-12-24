import uuid

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError

from app.config import settings
from app.exceptions import CustomExceptionA, CustomExceptionB
from app.handlers import (
    custom_exception_a_handler,
    custom_exception_b_handler,
    global_exception_handler,
    http_exception_handler,
    validation_exception_handler,
)
from app.routers import test_router, users_router

app = FastAPI(title=settings.app_name)


@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request_id = str(uuid.uuid4())
    request.state.request_id = request_id

    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response


app.include_router(users_router)
app.include_router(test_router)

app.add_exception_handler(CustomExceptionA, custom_exception_a_handler)
app.add_exception_handler(CustomExceptionB, custom_exception_b_handler)
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)


@app.get("/")
async def root():
    return {"message": "Hello, Error Handling Lab!"}
