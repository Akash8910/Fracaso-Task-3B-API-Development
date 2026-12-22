from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
    model_validator,
    FiniteFloat
)


class BinaryOperationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    num1: FiniteFloat = Field(description="First number")
    num2: FiniteFloat = Field(description="Second number")

    @model_validator(mode="before")
    @classmethod
    def reject_boolean_values(cls, data):
        if isinstance(data, dict):
            for field in ("num1", "num2"):
                if isinstance(data.get(field), bool):
                    raise ValueError(
                        f"{field} must be a number, not a boolean"
                    )
        return data


class UnaryOperationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    num1: FiniteFloat = Field(
        description="Number for the mathematical operation"
    )

    @model_validator(mode="before")
    @classmethod
    def reject_boolean_values(cls, data):
        if isinstance(data, dict):
            if isinstance(data.get("num1"), bool):
                raise ValueError(
                    "num1 must be a number, not a boolean"
                )
        return data
