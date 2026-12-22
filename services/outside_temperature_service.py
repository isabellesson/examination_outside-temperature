from models.outside_temperature_model import OutsideTemperatureModel
from models.create_outside_temperature_dto import CreateOutsideTemperatureDto
from models.create_outside_temperature_result import CreateOutsideTemperatureResult
from models.result_status_http import ResultStatusHttp
from repositories.outside_temperature_repository import OutsideTemperatureRepository

from datetime import datetime
from math import isfinite

class OutsideTemperatureService:

    def __init__(self, repository: OutsideTemperatureRepository):
        self._repository = repository

    def save_temperature(self, temperature_dto: CreateOutsideTemperatureDto) -> CreateOutsideTemperatureResult:

        if not temperature_dto.device_id.strip():
            return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)

        if temperature_dto.type != "temperature":
           return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)

        if not isfinite(temperature_dto.value):
            return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)

        if temperature_dto.location != "outside":
            return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)   

        if temperature_dto.unit != "°C":
            return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)

        timestamp = temperature_dto.timestamp

        if (not isinstance(timestamp, datetime) or timestamp.tzinfo is None or timestamp.utcoffset() is None):
            return CreateOutsideTemperatureResult(status=ResultStatusHttp.Invalid)

        outside_temperature_model = OutsideTemperatureModel(
            device_id = temperature_dto.device_id,
            type = temperature_dto.type,
            location = temperature_dto.location,
            value = temperature_dto.value,
            unit = temperature_dto.unit,
            timestamp = timestamp
        )

        self._repository.add_temperature(outside_temperature_model)

        return CreateOutsideTemperatureResult(status=ResultStatusHttp.Created, temperature = outside_temperature_model)

    def get_latest_temperature(self) -> OutsideTemperatureModel | None:
        return self._repository.get_latest_temperature()

    def get_all_temperatures(self) -> list[OutsideTemperatureModel]:
        return self._repository.get_all_temperatures()
    
    



        
