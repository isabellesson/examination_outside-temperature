from models.outside_temperature_model import OutsideTemperatureModel
from models.create_outside_temperature_dto import CreateOutsideTemperatureDto
from models.create_outside_temperature_result import CreateOutsideTemperatureResult
from models.result_status_http import ResultStatusHttp
from repositories.outside_temperature_repository import OutsideTemperatureRepository

from datetime import datetime

class OutsideTemperatureService:

    def __init__(self, repository: OutsideTemperatureRepository):
        self._repository = repository

    def save_temperature(self, temperature_dto: CreateOutsideTemperatureDto) -> CreateOutsideTemperatureResult:
