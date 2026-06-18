"""Update Appointment Use Case."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from uuid import UUID

from src.domain.repositories.appointment_repository import AppointmentRepository
from src.shared.exceptions.application_exception import ApplicationException


@dataclass
class UpdateAppointmentInput:
    """Input DTO for UpdateAppointment use case."""
    appointment_id: UUID
    title: Optional[str] = None
    description: Optional[str] = None
    appointment_date: Optional[datetime] = None
    duration_minutes: Optional[int] = None
    location: Optional[str] = None
    doctor_name: Optional[str] = None
    specialty: Optional[str] = None
    action: Optional[str] = None  # 'complete' | 'cancel' | 'reschedule'


@dataclass
class UpdateAppointmentOutput:
    """Output DTO for UpdateAppointment use case."""
    id: UUID
    patient_id: UUID
    title: str
    appointment_date: datetime
    status: str


class UpdateAppointmentUseCase:
    """Use Case: Update, complete, cancel or reschedule an appointment."""

    def __init__(self, appointment_repository: AppointmentRepository) -> None:
        self._appointment_repository = appointment_repository

    def execute(self, input_dto: UpdateAppointmentInput) -> UpdateAppointmentOutput:
        appointment = self._appointment_repository.find_by_id(input_dto.appointment_id)
        if not appointment:
            raise ApplicationException(
                message=f"Appointment with ID {input_dto.appointment_id} not found",
                code="APPOINTMENT_NOT_FOUND",
            )

        # Status transitions via entity methods (they enforce invariants)
        if input_dto.action == "complete":
            appointment.complete()
        elif input_dto.action == "cancel":
            appointment.cancel()
        elif input_dto.action == "reschedule":
            if not input_dto.appointment_date:
                raise ValueError("appointment_date is required for reschedule action")
            appointment.reschedule(input_dto.appointment_date, input_dto.duration_minutes)

        # Field updates (only when no action or action != reschedule for date/duration)
        if input_dto.title is not None:
            if len(input_dto.title) < 3:
                raise ValueError("Title must have at least 3 characters")
            appointment.title = input_dto.title

        if input_dto.description is not None:
            appointment.description = input_dto.description

        if input_dto.location is not None:
            if not input_dto.location:
                raise ValueError("Location is required")
            appointment.location = input_dto.location

        if input_dto.doctor_name is not None:
            appointment.doctor_name = input_dto.doctor_name

        if input_dto.specialty is not None:
            appointment.specialty = input_dto.specialty

        appointment.updated_at = datetime.utcnow()
        saved = self._appointment_repository.save(appointment)

        return UpdateAppointmentOutput(
            id=saved.id,
            patient_id=saved.patient_id,
            title=saved.title,
            appointment_date=saved.appointment_date,
            status=saved.status,
        )
