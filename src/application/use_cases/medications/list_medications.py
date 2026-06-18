"""List Medications Use Case."""
from dataclasses import dataclass
from datetime import datetime, time
from typing import Optional
from uuid import UUID

from src.domain.repositories.medication_repository import MedicationRepository
from src.domain.repositories.patient_repository import PatientRepository
from src.shared.exceptions.application_exception import ApplicationException


@dataclass
class MedicationItem:
    """Summary of a single medication."""
    id: UUID
    patient_id: UUID
    name: str
    dosage: str
    frequency: str
    schedule_times: list[time]
    start_date: datetime
    end_date: Optional[datetime]
    instructions: Optional[str]
    is_active: bool


@dataclass
class ListMedicationsOutput:
    """Output DTO for ListMedications use case."""
    medications: list[MedicationItem]
    total: int


class ListMedicationsByPatientUseCase:
    """Use Case: List all medications for a patient."""

    def __init__(
        self,
        medication_repository: MedicationRepository,
        patient_repository: PatientRepository,
    ) -> None:
        self._medication_repository = medication_repository
        self._patient_repository = patient_repository

    def execute(self, patient_id: UUID, active_only: bool = False) -> ListMedicationsOutput:
        patient = self._patient_repository.find_by_id(patient_id)
        if not patient:
            raise ApplicationException(
                message=f"Patient with ID {patient_id} not found",
                code="PATIENT_NOT_FOUND",
            )

        if active_only:
            medications = self._medication_repository.find_active_by_patient(patient_id)
        else:
            medications = self._medication_repository.find_by_patient(patient_id)

        items = [
            MedicationItem(
                id=m.id,
                patient_id=m.patient_id,
                name=m.name,
                dosage=m.dosage,
                frequency=m.frequency,
                schedule_times=m.schedule_times,
                start_date=m.start_date,
                end_date=m.end_date,
                instructions=m.instructions,
                is_active=m.is_active,
            )
            for m in medications
        ]

        return ListMedicationsOutput(medications=items, total=len(items))
