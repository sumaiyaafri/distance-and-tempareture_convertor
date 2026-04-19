from fastapi import APIRouter
from app.api.schemas.convert_tempareture import ConvertTemperatureRequest, ConvertTemparetureResponse
from app.service.convert_tempareture import convert_temperature

router  = APIRouter()

@router.post("/convert_tempareture", response_model = ConvertTemparetureResponse, summary="Tempareture convertion")
def convert_tempareture_endpoint(payload:ConvertTemperatureRequest) -> ConvertTemparetureResponse:
    """
    endpoint to convert distance
    """

    return convert_temperature(payload)