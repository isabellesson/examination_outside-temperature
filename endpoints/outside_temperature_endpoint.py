from models.create_outside_temperature_dto import CreateOutsideTemperatureDto
from models.result_status_http import ResultStatusHttp
from repositories.outside_temperature_repository import OutsideTemperatureRepository
from services.outside_temperature_service import OutsideTemperatureService

from fastapi import APIRouter, HTTPException, status

repository = OutsideTemperatureRepository()
service = OutsideTemperatureService(repository)

router = APIRouter()

def get_outside_temperature_service() -> OutsideTemperatureService:
    return service

@router.post("", status_code=status.HTTP_201_CREATED)
def save_temperature(temperature_dto: CreateOutsideTemperatureDto):
    
    result = service.save_temperature(temperature_dto)

    if result.status == ResultStatusHttp.Invalid:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
        detail="Invalid outside temperature data")

    return result.temperature

@router.get("/latest")
def get_latest_temperature(): 
    temperature = service.get_latest_temperature()

    if temperature is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
        detail="No outside temperature data available")

    return temperature

@router.get("")
def get_all_temperatures():
    temperatures = service.get_all_temperatures()

    if not temperatures:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
        detail="No outside temperature data available")
        
    return temperatures


# För get_latest_temperature och get_all_temperatures har jag lagt till HTTPException med statuskod 404 (Not Found).
# Den hanteringen saknades i min C#-implementation.
   
                            














