import pytest


def test_addition(client):
    response = client.post(
        "/api/calculator/add",
        json={"num1": 20, "num2": 10}
    )

    assert response.status_code == 200
    assert response.json() == {
        "success": True,
        "operation": "addition",
        "num1": 20,
        "num2": 10,
        "result": 30
    }


def test_subtraction(client):
    response = client.post(
        "/api/calculator/subtract",
        json={"num1": 20, "num2": 10}
    )

    assert response.status_code == 200
    assert response.json()["result"] == 10


def test_multiplication(client):
    response = client.post(
        "/api/calculator/multiply",
        json={"num1": 20, "num2": 10}
    )

    assert response.status_code == 200
    assert response.json()["result"] == 200


def test_division(client):
    response = client.post(
        "/api/calculator/divide",
        json={"num1": 20, "num2": 5}
    )

    assert response.status_code == 200
    assert response.json() == {
        "success": True,
        "operation": "division",
        "result": 4
    }


def test_percentage(client):
    response = client.post(
        "/api/calculator/percentage",
        json={"num1": 20, "num2": 200}
    )

    assert response.status_code == 200
    assert response.json()["result"] == 40


def test_square_root(client):
    response = client.post(
        "/api/calculator/sqrt",
        json={"num1": 25}
    )

    assert response.status_code == 200
    assert response.json()["result"] == 5


def test_power(client):
    response = client.post(
        "/api/calculator/power",
        json={"num1": 2, "num2": 3}
    )

    assert response.status_code == 200
    assert response.json()["result"] == 8


def test_modulus(client):
    response = client.post(
        "/api/calculator/modulus",
        json={"num1": 20, "num2": 3}
    )

    assert response.status_code == 200
    assert response.json()["result"] == 2


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "success": True,
        "message": "Calculator API is running"
    }
