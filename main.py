from fastapi import FastAPI # skapar själva API-applikationen.

from endpoints.outside_temperature_endpoint import router as outside_temperature_router

# Skapar FastAPI-applikationen med titel och beskrivning.
app = FastAPI(
    title="Outside Temperature API",
    description="API for retrieving outside temperature data.",
)

# Registrerar routern för utomhustemperatur och anger dess URL-prefix och tagg.
app.include_router(outside_temperature_router, prefix="/outside-temperature", tags=["Outside Temperature"])

