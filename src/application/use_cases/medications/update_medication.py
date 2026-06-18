"""Update Medication Use Case."""
from dataclasses import dataclass
from datetime import datetime, time
from typing import Optional
from uuid import UUID

from src.domain.repositories.medication_repository import MedicationRepository
from src.shared.exceptions.application_exception import ApplicationException

_VALID_FREQUENCIES = ["daily", "twice_daily", "three_times_daily", "as_needed"]


@dataclass
class UpdateMedicationInput:
    """Input DTO for UpdateMedication use case."""
    medication_id: UUID
    name: Optional[str] = None
    dosage: Optional[str] = None
    frequency: Optional[str] = None
    schedule_times: Optional[list[time]] = None
    end_date: Optional[datetime] = None
    instructions: Optional[str] = None


@dataclass
class UpdateMedicationOutput:
    """Output DTO for UpdateMedication use case."""
    id: UUID
    patient_id: UUID
    name: str
    dosage: str
    frequency: str
    is_active: bool


class UpdateMedicationUseCase:
    """Use Case: Update an existing medication's details."""

    def __init__(self, medication_repository: MedicationRepository) -> None:
        self._medication_repository = medication_repository

    def execute(self, input_dto: UpdateMedicationInput) -> UpdateMedicationOutput:
        medication = self._medication_repository.find_by_id(input_dto.medication_id)
        if not medication:
            raise ApplicationException(
                message=f"Medication with ID {input_dto.medication_id} not found",
                code="MEDICATION_NOT_FOUND",
            )

        if input_dto.name is not None:
            if len(input_dto.name) < 2:
                raise ValueError("Medication name must have at least 2 characters")
            medication.name = input_dto.name

        if input_dto.dosage is not None:
            if not input_dto.dosage:
                raise ValueError("Dosage is required")
            medication.dosage = input_dto.dosage

        if input_dto.frequency is not None:
            if input_dto.frequency not in _VALID_FREQUENCIES:
                raise ValueError(f"Invalid frequency. Must be one of {_VALID_FREQUENCIES}")
            medication.frequency = input_dto.frequency

        if input_dto.schedule_times is not None:
            medication.update_schedule(input_dto.schedule_times)

        if input_dto.end_date is not None:
            if input_dto.end_date < medication.start_date:
                raise ValueError("End date cannot be before start date")
            medication.end_date = input_dto.end_date

        if input_dto.instructions is not None:
            medication.instructions = input_dto.instructions

        medication.updated_at = datetime.utcnow()
        saved = self._medication_repository.save(medication)

        return UpdateMedicationOutput(
            id=saved.id,
            patient_id=saved.patient_id,
            name=saved.name,
            dosage=saved.dosage,
            frequency=saved.frequency,
            is_active=saved.is_active,
        )
