# Importerar BaseModel för att skapa modeller och validera inkommande data.
from pydantic import BaseModel

# Importerar datetime för att hantera datum och tid.

from datetime import datetime

class OutsideTemperatureModel(BaseModel):
    device_id: str
    type: str
    location: str
    value: float
    unit: str
    timestamp: datetime




