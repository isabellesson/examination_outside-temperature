# BaseModel = skapar modeller och validera inkommande data.
# Field = för att kunna ange valideringsregler.
# ConfigDict = konfigurera modellen
# field_validator = för egen validering av specifika fält.
from pydantic import BaseModel, Field, ConfigDict, field_validator

# Importerar datetime för att hantera datum och tid.
from datetime import datetime

# Importerar Literal för att kontrollera begränsade strängvärden. 
from typing import Literal

class CreateOutsideTemperatureDto(BaseModel):

    # Gör så att värden innehåller ett giltigt tal och ej NaN (Not a Number) eller Infintiy.
    model_config = ConfigDict(allow_inf_nan=False)

    # deviceId måste innehålla minst ett tecken som inte är blanksteg samt alias pga snake_case.
    device_id: str = Field(pattern=r"\S", alias="deviceId")
    # Måste vara "temperature"
    type: Literal["temperature"]
    # Måste vara "outside"
    location: Literal["outside"]
    value: float
    # Endast "°C" accepteras.
    unit: Literal["°C"]
    # Måste vara ett giltigt datum och tid
    timestamp: datetime

    # Validerar att timestamp innehåller tidszonsinformation.
    @field_validator("timestamp")
    @classmethod
    def validate_timestamp(cls, value: datetime):
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Timestamp must include timezone information.")
        return value

# Till skillnad från min C#-lösning har jag tagit bort begränsningen som kräver att temperaturvärdet ska ligga mellan -100 och 100. 
# Detta eftersom något sådant intervall inte är ett krav för utomhustemperatur. 