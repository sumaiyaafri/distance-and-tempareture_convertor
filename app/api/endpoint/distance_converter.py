from fastapi import APIRouter
from app.api.schemas.distance_converter import ConvertRequest, ConvertResponse
from app.service.distance_converter import convert_distance


router  = APIRouter()

@router.post("/distance_converter", response_model = ConvertResponse, summary="distance convert")
def distance_converter_endpoint(payload:ConvertRequest) -> ConvertResponse:
    """
    endpoint to convert distance
    """

    return convert_distance(payload)