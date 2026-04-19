from pydantic import BaseModel, Field
from typing import Annotated, Literal

# converter request
class ConvertTemperatureRequest(BaseModel):
    value: Annotated[
        float,
        Field(..., description="value to convert", example=10)
    ]

    conversion_type: Annotated[
        Literal[
            "C_to_F",
            "C_to_K",
            "F_to_C",
            "F_to_K",
            "K_to_C",
            "K_to_F"
        ],
        Field(..., description="type of conversion", example="m_to_km")
    ]

    model_config = {
        "extra": "forbid",
        "json_schema_extra": {
            "example": {
                "value": 34,
                "conversion_type": "C_to_F"
            }
        }
    }


class ConvertTemparetureResponse(BaseModel):
    result: float = Field(
        ...,
        description="converted result",
        example=1
    )

    model_config = {
        "extra": "forbid"
    }