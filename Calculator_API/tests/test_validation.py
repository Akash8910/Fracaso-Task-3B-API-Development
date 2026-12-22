import pytest


@pytest.mark.parametrize(
    "payload",
    [
        {"num2": 10},                         # Missing num1
        {"num1": 20},                         # Missing num2
        {"num1": "hello", "num2": 10},        # Invalid string
        {"num1": 20, "num2": "hello"},        # Invalid string
        {"num1": None, "num2": 10},            # Null value
        {"num1": 20, "num2": None},            # Null value
        {"num1": True, "num2": 10},            # Boolean value
        {"num1": 20, "num2": False},           # Boolean value
        {"num1": 20, "num2": 10, "num3": 5},  # Extra field
        {},                                   # Empty request
    ]
)
def test_invalid_binary_inputs(client, payload):
    response = client.post(
        "/api/calculator/add",
        json=payload
    )

    assert response.status_code == 400

    data = response.json()

    assert data["success"] is False
    assert data["error"]["code"] == "INVALID_INPUT"


def test_invalid_unary_input(client):
    response = client.post(
        "/api/calculator/sqrt",
        json={"num1": "hello"}
    )

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "INVALID_INPUT"


def test_missing_unary_input(client):
    response = client.post(
        "/api/calculator/sqrt",
        json={}
    )

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "INVALID_INPUT"


def test_division_by_zero(client):
    response = client.post(
        "/api/calculator/divide",
        json={"num1": 20, "num2": 0}
    )

    assert response.status_code == 400
    assert response.json() == {
        "success": False,
        "error": {
            "code": "DIVISION_BY_ZERO",
            "message": "Division by zero is not allowed"
        }
    }


def test_modulus_by_zero(client):
    response = client.post(
        "/api/calculator/modulus",
        json={"num1": 20, "num2": 0}
    )

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "DIVISION_BY_ZERO"


def test_negative_square_root(client):
    response = client.post(
        "/api/calculator/sqrt",
        json={"num1": -25}
    )

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "INVALID_SQUARE_ROOT"


def test_unknown_endpoint(client):
    response = client.post(
        "/api/calculator/unknown",
        json={"num1": 20, "num2": 10}
    )

    assert response.status_code == 404


def test_incorrect_http_method(client):
    response = client.get("/api/calculator/add")

    assert response.status_code == 405


def test_non_finite_result(client):
    response = client.post(
        "/api/calculator/multiply",
        json={"num1": 1e308, "num2": 1e308}
    )

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "INVALID_RESULT"
