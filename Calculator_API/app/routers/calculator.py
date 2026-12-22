from fastapi import APIRouter

from app.schemas import (
    BinaryOperationRequest,
    UnaryOperationRequest
)

from app.services import (
    add,
    subtract,
    multiply,
    divide,
    percentage,
    square_root,
    power,
    modulus
)


router = APIRouter(
    prefix="/api/calculator",
    tags=["Calculator"]
)


@router.post("/add")
def addition(data: BinaryOperationRequest):
    result = add(data.num1, data.num2)

    return {
        "success": True,
        "operation": "addition",
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }


@router.post("/subtract")
def subtraction(data: BinaryOperationRequest):
    result = subtract(data.num1, data.num2)

    return {
        "success": True,
        "operation": "subtraction",
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }


@router.post("/multiply")
def multiplication(data: BinaryOperationRequest):
    result = multiply(data.num1, data.num2)

    return {
        "success": True,
        "operation": "multiplication",
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }


@router.post("/divide")
def division(data: BinaryOperationRequest):
    result = divide(data.num1, data.num2)

    return {
        "success": True,
        "operation": "division",
        "result": result
    }


@router.post("/percentage")
def calculate_percentage(data: BinaryOperationRequest):
    result = percentage(data.num1, data.num2)

    return {
        "success": True,
        "operation": "percentage",
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }


@router.post("/sqrt")
def calculate_square_root(data: UnaryOperationRequest):
    result = square_root(data.num1)

    return {
        "success": True,
        "operation": "square_root",
        "num1": data.num1,
        "result": result
    }


@router.post("/power")
def calculate_power(data: BinaryOperationRequest):
    result = power(data.num1, data.num2)

    return {
        "success": True,
        "operation": "power",
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }


@router.post("/modulus")
def calculate_modulus(data: BinaryOperationRequest):
    result = modulus(data.num1, data.num2)

    return {
        "success": True,
        "operation": "modulus",
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }
