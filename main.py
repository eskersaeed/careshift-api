from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.patients import router as patients_router

app = FastAPI(
    title="CareShift API",
    description="Clinical ward management system",
    version="0.1.0",
)

# Allow frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"message": "CareShift API is running"}


app.include_router(patients_router, prefix="/api/patients", tags=["Patients"])