"""Deactivate Medication Use Case."""
from uuid import UUID

from src.domain.repositories.medication_repository import MedicationRepository
from src.shared.exceptions.application_exception import ApplicationException


class DeactivateMedicationUseCase:
    """Use Case: Deactivate (soft-delete) a medication."""

    def __init__(self, medication_repository: MedicationRepository) -> None:
        self._medication_repository = medication_repository

    def execute(self, medication_id: UUID) -> None:
        medication = self._medication_repository.find_by_id(medication_id)
        if not medication:
            raise ApplicationException(
                message=f"Medication with ID {medication_id} not found",
                code="MEDICATION_NOT_FOUND",
            )
        medication.deactivate()
        self._medication_repository.save(medication)
