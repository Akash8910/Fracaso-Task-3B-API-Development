import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.routers.calculator import router as calculator_router
from app.services import CalculatorError


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="Calculator REST API",
    description="A REST API that performs basic and advanced mathematical operations.",
    version="1.0.0"
)


# Register the calculator routes
app.include_router(calculator_router)


# Handle invalid request data
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    errors = [
        {
            "field": ".".join(str(part) for part in error["loc"]),
            "message": error["msg"]
        }
        for error in exc.errors()
    ]

    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "error": {
                "code": "INVALID_INPUT",
                "message": "Request validation failed",
                "details": errors
            }
        }
    )


# Handle calculator-specific errors
@app.exception_handler(CalculatorError)
async def calculator_exception_handler(
    request: Request,
    exc: CalculatorError
):
    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "error": {
                "code": exc.code,
                "message": exc.message
            }
        }
    )


# Handle unexpected server errors
@app.exception_handler(Exception)
async def general_exception_handler(
    request: Request,
    exc: Exception
):
    logger.exception("Unexpected server error")

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": {
                "code": "INTERNAL_SERVER_ERROR",
                "message": "An unexpected server error occurred"
            }
        }
    )


@app.get("/")
def home():
    return {
        "success": True,
        "message": "Calculator API is running"
    }
