from fastapi import FastAPI

from endpoints.outside_temperature_endpoint import router as outside_temperature_router

app = FastAPI(
    title="Outside Temperature API",
    description="API for retrieving outside temperature data.",
)

app.include_router(outside_temperature_router, prefix="/outside-temperature", tags=["Outside Temperature"])

