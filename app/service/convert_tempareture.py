from app.api.schemas.convert_tempareture import ConvertTemperatureRequest, ConvertTemparetureResponse


def convert_temperature(data: ConvertTemperatureRequest) -> ConvertTemparetureResponse:
    """
    Business logic for temperature conversion
    """

    value = data.value
    conversion = data.conversion_type

    # Celsius → Fahrenheit
    if conversion == "C_to_F":
        result = (value * 9/5) + 32

    # Celsius → Kelvin
    elif conversion == "C_to_K":
        result = value + 273.15

    # Fahrenheit → Celsius
    elif conversion == "F_to_C":
        result = (value - 32) * 5/9

    # Fahrenheit → Kelvin
    elif conversion == "F_to_K":
        result = (value - 32) * 5/9 + 273.15

    # Kelvin → Celsius
    elif conversion == "K_to_C":
        result = value - 273.15

    # Kelvin → Fahrenheit
    elif conversion == "K_to_F":
        result = (value - 273.15) * 9/5 + 32

    else:
        result = 0  # fallback (should never happen due to Literal)

    return ConvertTemparetureResponse(result=result)