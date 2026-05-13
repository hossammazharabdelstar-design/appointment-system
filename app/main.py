from fastapi import FastAPI
from app.api.routes.appointments import router as appointments_router

app = FastAPI(
    title="Appointment System API",
    description="Medical appointment booking system",
    version="1.0.0",
)

app.include_router(appointments_router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "ok"}
