from pydantic import BaseModel, Field
from typing import Annotated, Literal

# converter request
class ConvertRequest(BaseModel):
    value: Annotated[
        float,
        Field(..., description="value to convert", example=10)
    ]

    conversion_type: Annotated[
        Literal[
            "m_to_km",
            "m_to_cm",
            "km_to_m",
            "km_to_cm",
            "cm_to_m",
            "cm_to_km"
        ],
        Field(..., description="type of conversion", example="m_to_km")
    ]

    model_config = {
        "extra": "forbid",
        "json_schema_extra": {
            "example": {
                "value": 1000,
                "conversion_type": "m_to_km"
            }
        }
    }



# converter response
class ConvertResponse(BaseModel):
    result: float = Field(
        ...,
        description="converted result",
        example=1
    )

    model_config = {
        "extra": "forbid"
    }