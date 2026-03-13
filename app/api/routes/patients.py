from fastapi import APIRouter, HTTPException

from app.schemas.patient import PatientResponse, PatientStatus

router = APIRouter()

# Temporary hardcoded data — will come from PostgreSQL later
FAKE_PATIENTS = [
    PatientResponse(
        id=1,
        name="Sarah Jones",
        nhs_number="485 777 3456",
        age=34,
        temperature=36.6,
        status=PatientStatus.admitted,
    ),
    PatientResponse(
        id=2,
        name="James Wright",
        nhs_number="321 456 7890",
        age=67,
        temperature=37.2,
        status=PatientStatus.pending,
    ),
    PatientResponse(
        id=3,
        name="Mary Thompson",
        nhs_number="654 321 0987",
        age=45,
        temperature=36.9,
        status=PatientStatus.discharged,
    ),
]


@router.get("/", response_model=list[PatientResponse])
async def get_patients():
    """Get all patients on the ward."""
    return FAKE_PATIENTS


@router.get("/{patient_id}", response_model=PatientResponse)
async def get_patient(patient_id: int):
    """Get a single patient by ID."""
    for patient in FAKE_PATIENTS:
        if patient.id == patient_id:
            return patient
    raise HTTPException(status_code=404, detail="Patient not found")