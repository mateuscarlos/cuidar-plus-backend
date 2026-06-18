"""Create Appointment Use Case."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from uuid import UUID

from src.domain.entities.appointment import Appointment
from src.domain.repositories.appointment_repository import AppointmentRepository
from src.domain.repositories.patient_repository import PatientRepository
from src.shared.exceptions.application_exception import ApplicationException


@dataclass
class CreateAppointmentInput:
    """Input DTO for CreateAppointment use case."""
    patient_id: UUID
    title: str
    appointment_date: datetime
    duration_minutes: int
    location: str
    description: Optional[str] = None
    doctor_name: Optional[str] = None
    specialty: Optional[str] = None


@dataclass
class CreateAppointmentOutput:
    """Output DTO for CreateAppointment use case."""
    id: UUID
    patient_id: UUID
    title: str
    appointment_date: datetime
    duration_minutes: int
    location: str
    status: str


class CreateAppointmentUseCase:
    """Use Case: Schedule a new appointment for a patient."""

    def __init__(
        self,
        appointment_repository: AppointmentRepository,
        patient_repository: PatientRepository,
    ) -> None:
        self._appointment_repository = appointment_repository
        self._patient_repository = patient_repository

    def execute(self, input_dto: CreateAppointmentInput) -> CreateAppointmentOutput:
        patient = self._patient_repository.find_by_id(input_dto.patient_id)
        if not patient:
            raise ApplicationException(
                message=f"Patient with ID {input_dto.patient_id} not found",
                code="PATIENT_NOT_FOUND",
            )

        appointment = Appointment.create(
            patient_id=input_dto.patient_id,
            title=input_dto.title,
            appointment_date=input_dto.appointment_date,
            duration_minutes=input_dto.duration_minutes,
            location=input_dto.location,
            description=input_dto.description,
            doctor_name=input_dto.doctor_name,
            specialty=input_dto.specialty,
        )

        saved = self._appointment_repository.save(appointment)

        return CreateAppointmentOutput(
            id=saved.id,
            patient_id=saved.patient_id,
            title=saved.title,
            appointment_date=saved.appointment_date,
            duration_minutes=saved.duration_minutes,
            location=saved.location,
            status=saved.status,
        )
