"""List Appointments Use Case."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from uuid import UUID

from src.domain.repositories.appointment_repository import AppointmentRepository
from src.domain.repositories.patient_repository import PatientRepository
from src.shared.exceptions.application_exception import ApplicationException


@dataclass
class AppointmentItem:
    """Summary of a single appointment."""
    id: UUID
    patient_id: UUID
    title: str
    description: Optional[str]
    appointment_date: datetime
    duration_minutes: int
    location: str
    doctor_name: Optional[str]
    specialty: Optional[str]
    status: str


@dataclass
class ListAppointmentsOutput:
    """Output DTO for ListAppointments use case."""
    appointments: list[AppointmentItem]
    total: int


class ListAppointmentsByPatientUseCase:
    """Use Case: List appointments for a patient (all or upcoming only)."""

    def __init__(
        self,
        appointment_repository: AppointmentRepository,
        patient_repository: PatientRepository,
    ) -> None:
        self._appointment_repository = appointment_repository
        self._patient_repository = patient_repository

    def execute(self, patient_id: UUID, upcoming_only: bool = False) -> ListAppointmentsOutput:
        patient = self._patient_repository.find_by_id(patient_id)
        if not patient:
            raise ApplicationException(
                message=f"Patient with ID {patient_id} not found",
                code="PATIENT_NOT_FOUND",
            )

        if upcoming_only:
            appointments = self._appointment_repository.find_upcoming_by_patient(patient_id)
        else:
            appointments = self._appointment_repository.find_by_patient(patient_id)

        items = [
            AppointmentItem(
                id=a.id,
                patient_id=a.patient_id,
                title=a.title,
                description=a.description,
                appointment_date=a.appointment_date,
                duration_minutes=a.duration_minutes,
                location=a.location,
                doctor_name=a.doctor_name,
                specialty=a.specialty,
                status=a.status,
            )
            for a in appointments
        ]

        return ListAppointmentsOutput(appointments=items, total=len(items))
