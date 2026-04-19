from app.api.schemas.distance_converter import ConvertRequest, ConvertResponse



def convert_distance(data: ConvertRequest) -> ConvertResponse:
    """
    Business logic for converting meter, kilometer, centimeter
    using meter as base unit
    """

    # STEP 1: convert input → meters
    if data.conversion_type == "m_to_km":
        result = data.value / 1000

    elif data.conversion_type == "m_to_cm":
        result = data.value * 100

    elif data.conversion_type == "km_to_m":
        result = data.value * 1000

    elif data.conversion_type == "km_to_cm":
        result = data.value * 100000

    elif data.conversion_type == "cm_to_m":
        result = data.value / 100

    elif data.conversion_type == "cm_to_km":
        result = data.value / 100000

    else:
        result = 0  # fallback (should not happen due to Literal validation)

    return ConvertResponse(result=result)