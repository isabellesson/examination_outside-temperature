from models.outside_temperature_model import OutsideTemperatureModel

class OutsideTemperatureRepository:
    def __init__(self):
        self._temperature: list[OutsideTemperatureModel] = [] # Lagrar alla OK mätningar i en lista.

    def add_temperature(self, temperature_model: OutsideTemperatureModel) -> None:
        self._temperature.append(temperature_model) # Lägger till en ny mätning i listan. temperature_model = förkortning.

    def get_latest_temperature(self) -> OutsideTemperatureModel | None:
        if not self._temperature: # kontrollerar om listan är tom.
            return None # Returnera inget om det ej finns någon mätning.
        
        return self._temperature[-1] # Hämtar den senaste sparade mätningen.

    def get_all_temperatures(self) -> list[OutsideTemperatureModel]:
        return self._temperature.copy() # Returnerar en kopia av listan med alla sparade mätningar.


# Till skillnad från C#-versionen sparas alla mätningar, även om temperaturen är oförändrad. 
# Detta pga att jag ska kunna hämta historiken och se när mätningarna togs.

        