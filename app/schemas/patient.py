from pydantic import BaseModel
from enum import Enum


class PatientStatus(str, Enum):
    admitted = "admitted"
    pending = "pending"
    discharged = "discharged"


class PatientResponse(BaseModel):
    id: int
    name: str
    nhs_number: str
    age: int
    temperature: float
    status: PatientStatus