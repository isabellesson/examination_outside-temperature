from models.outside_temperature_model import OutsideTemperatureModel
from models.create_outside_temperature_dto import CreateOutsideTemperatureDto
from models.create_outside_temperature_result import CreateOutsideTemperatureResult
from models.result_status_http import ResultStatusHttp
from repositories.outside_temperature_repository import OutsideTemperatureRepository

from datetime import datetime
from math import isfinite # kontrollerar att värdet inte är NaN eller oändlighet (inf).

class OutsideTemperatureService:

    # Tar emot Repository via konstruktorn.
    def __init__(self, repository: OutsideTemperatureRepository):
        self._repository = repository

    # Validerar och sparar en ny utomhustemperatur.
    def save_temperature(self, temperature_dto: CreateOutsideTemperatureDto) -> CreateOutsideTemperatureResult:

        # Kontrollerar att device_id inte är tomt eller endast innehåller blanksteg.
        if not temperature_dto.device_id.strip():
            return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)

        if temperature_dto.type != "temperature":
           return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)

        # Kontrollerar att temperaturvärdet är ett giltigt ändligt tal.
        if not isfinite(temperature_dto.value):
            return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)

        if temperature_dto.location != "outside":
            return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)   

        if temperature_dto.unit != "°C":
            return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)

        timestamp = temperature_dto.timestamp

        # Kontrollerar att tidpunkten är ett datetime-objekt med tidszon.
        if (not isinstance(timestamp, datetime) or timestamp.tzinfo is None or timestamp.utcoffset() is None):
            return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)

        # Skapar en modell med den validerade temperaturinformationen.
        outside_temperature_model = OutsideTemperatureModel(
            device_id = temperature_dto.device_id,
            type = temperature_dto.type,
            location = temperature_dto.location,
            value = temperature_dto.value,
            unit = temperature_dto.unit,
            timestamp = timestamp
        )

        # Skickar modellen till Repository för att sparas
        self._repository.add_temperature(outside_temperature_model)

        # Returnerar resultatet med status "Created" och den sparade mätningen.
        return CreateOutsideTemperatureResult(status=ResultStatusHttp.Created, temperature = outside_temperature_model)
    
    # Hämtar den senast registrerade utomhustemperaturen från Repository.
    def get_latest_temperature(self) -> OutsideTemperatureModel | None:
        return self._repository.get_latest_temperature()
    
    # Hämtar alla registrerade utomhustemperaturer från Repository.
    def get_all_temperatures(self) -> list[OutsideTemperatureModel]:
        return self._repository.get_all_temperatures()
    
    



        
