from dataclasses import dataclass
from models.outside_temperature_model import OutsideTemperatureModel
from models.result_status_http import ResultStatusHttp

@dataclass
class CreateOutsideTemperatureResult:
    status: ResultStatusHttp # anger vilken HTTP-status som resultatet har.
    temperature: OutsideTemperatureModel | None = None # innehåller temperaturmätningen om det finns. "None" som standard om inget annat anges.

