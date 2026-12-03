''' Function tools over Northfield General's (mock) hospital systems 

Each function is written to be readable by a language model: the docstring says
what it does, and every argument carries a description.
'''

import json
from pathlib import Path
from typing import Annotated

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_data(filename: str) -> list[dict]:
    return json.loads((DATA_DIR / filename).read_text(encoding="utf-8"))

def find_patient(
    name: Annotated[str, "Full or partial patient name, eg. 'Rivera'"],
) -> str:
    """Look up patient records by name in the hospital registry."""
    matches = [
        p for p in load_data("patients.json")
        if name.lower() in p["name"].lower()
    ]
    if not matches:
        return f"No matching patient found for '{name}'"
    return json.dumps(matches)

def get_appointments(
    patient_id: Annotated[str, "Patient ID number, eg. 'PAT-1001'"],    
) -> str:
    """ Return all upcoming appointments for a given patient ID. """
    appts = [
        a for a in load_data("appointments.json")
        if a["patient_id"] == patient_id
    ]
    if not appts:
        return f"No upcoming appointments found for patient ID '{patient_id}'"
    return json.dumps(appts)

def book_appointment(
    patient_id: Annotated[str, "Patient ID number, eg. 'PAT-1001'"],
    department: Annotated[str, "Hospital department for the appointment, eg. 'Cardiology'"],
    preferred_day: Annotated[str, "Appointment date in YYYY-MM-DD format"],
) -> str:
    """ Book a new appointment for a given patient ID and return the confirmation details. """
    # In a real system, this would update the database. Here we just simulate it.
    confirmation = f"NGH-{patient_id[-4:]}-{patient_id[-4:]}-{preferred_day.replace('-', '')}"
    return json.dumps({
       "status": "confirmed",
       "confirmationCode" : confirmation,
       "patientId" : patient_id,
       "department" : department,
       "date" : preferred_day,
       "instructions:": "Please arrive 15 minutes early and bring your ID and insurance card.",
   })
    
