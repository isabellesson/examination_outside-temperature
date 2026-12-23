from models.create_outside_temperature_dto import CreateOutsideTemperatureDto
from models.result_status_http import ResultStatusHttp
from repositories.outside_temperature_repository import OutsideTemperatureRepository
from services.outside_temperature_service import OutsideTemperatureService

from fastapi import APIRouter, HTTPException, status

# Skapar repository och service för att hantera utomhustemperaturdata
repository = OutsideTemperatureRepository()
service = OutsideTemperatureService(repository)

# Skapar en router för att hantera API-endpoints relaterade till utomhustemperatur
router = APIRouter()

# Returnerar Service-instansen.
def get_outside_temperature_service() -> OutsideTemperatureService:
    return service

# POST = sparar en ny utomhustemperatur.
# Returnerar HTTP 201 Created om mätningen sparades korrekt.
@router.post("", status_code=status.HTTP_201_CREATED)
def save_temperature(temperature_dto: CreateOutsideTemperatureDto):
    
    result = service.save_temperature(temperature_dto)

    # Kontrollerar om mätningen innehåller ogiltig data.
    if result.status == ResultStatusHttp.Invalid:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
        detail="Invalid outside temperature data")

    return result.temperature

# GET = hämtar den senaste registrerade utomhustemperaturen.
@router.get("/latest")
def get_latest_temperature(): 
    temperature = service.get_latest_temperature()

    # Returnerar HTTP 404 Not Found om det inte finns någon mätning.
    if temperature is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
        detail="No outside temperature data available")

    return temperature

# GET = hämtar alla registrerade utomhustemperaturer.
@router.get("")
def get_all_temperatures():
    temperatures = service.get_all_temperatures()

    # Returnerar HTTP 404 Not Found om databasen saknar mätningar.
    if not temperatures:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
        detail="No outside temperature data available")
        
    return temperatures


# För get_latest_temperature och get_all_temperatures har jag lagt till HTTPException med statuskod 404 (Not Found).
# Den hanteringen saknades i min C#-implementation.
   
                            














