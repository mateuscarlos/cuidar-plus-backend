"""SQLAlchemy Appointment Repository Implementation."""
from datetime import datetime
from typing import Optional
from uuid import UUID

from sqlalchemy.orm import Session

from src.domain.entities.appointment import Appointment
from src.domain.repositories.appointment_repository import AppointmentRepository
from src.infrastructure.database.models.appointment_model import AppointmentModel


class SQLAlchemyAppointmentRepository(AppointmentRepository):
    """SQLAlchemy implementation of AppointmentRepository."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def save(self, appointment: Appointment) -> Appointment:
        """Persist appointment to database."""
        model = self._to_model(appointment)
        self._session.merge(model)
        self._session.flush()
        return self._to_entity(model)

    def find_by_id(self, appointment_id: UUID) -> Optional[Appointment]:
        """Find appointment by ID."""
        model = self._session.query(AppointmentModel).filter(
            AppointmentModel.id == appointment_id
        ).first()
        return self._to_entity(model) if model else None

    def find_by_patient(self, patient_id: UUID) -> list[Appointment]:
        """Find all appointments for a specific patient, newest first."""
        models = self._session.query(AppointmentModel).filter(
            AppointmentModel.patient_id == patient_id
        ).order_by(AppointmentModel.appointment_date.desc()).all()
        return [self._to_entity(m) for m in models]

    def find_upcoming_by_patient(self, patient_id: UUID) -> list[Appointment]:
        """Find future scheduled appointments for a specific patient."""
        now = datetime.utcnow()
        models = self._session.query(AppointmentModel).filter(
            AppointmentModel.patient_id == patient_id,
            AppointmentModel.appointment_date >= now,
            AppointmentModel.status == "scheduled",
        ).order_by(AppointmentModel.appointment_date.asc()).all()
        return [self._to_entity(m) for m in models]

    def find_by_date_range(self, start_date: datetime, end_date: datetime) -> list[Appointment]:
        """Find appointments within a date range."""
        models = self._session.query(AppointmentModel).filter(
            AppointmentModel.appointment_date >= start_date,
            AppointmentModel.appointment_date <= end_date,
        ).order_by(AppointmentModel.appointment_date.asc()).all()
        return [self._to_entity(m) for m in models]

    def delete(self, appointment_id: UUID) -> None:
        """Delete appointment by ID."""
        self._session.query(AppointmentModel).filter(
            AppointmentModel.id == appointment_id
        ).delete()

    @staticmethod
    def _to_model(appointment: Appointment) -> AppointmentModel:
        """Convert domain entity to database model."""
        return AppointmentModel(
            id=appointment.id,
            patient_id=appointment.patient_id,
            title=appointment.title,
            description=appointment.description,
            appointment_date=appointment.appointment_date,
            duration_minutes=appointment.duration_minutes,
            location=appointment.location,
            doctor_name=appointment.doctor_name,
            specialty=appointment.specialty,
            status=appointment.status,
            reminder_sent=appointment.reminder_sent,
            created_at=appointment.created_at,
            updated_at=appointment.updated_at,
        )

    @staticmethod
    def _to_entity(model: AppointmentModel) -> Appointment:
        """Convert database model to domain entity."""
        return Appointment(
            id=model.id,
            patient_id=model.patient_id,
            title=model.title,
            description=model.description,
            appointment_date=model.appointment_date,
            duration_minutes=model.duration_minutes,
            location=model.location,
            doctor_name=model.doctor_name,
            specialty=model.specialty,
            status=model.status,
            reminder_sent=model.reminder_sent,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )
