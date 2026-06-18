"""SQLAlchemy Medication Repository Implementation."""
from typing import Optional
from uuid import UUID

from sqlalchemy.orm import Session

from src.domain.entities.medication import Medication
from src.domain.repositories.medication_repository import MedicationRepository
from src.infrastructure.database.models.medication_model import MedicationModel


class SQLAlchemyMedicationRepository(MedicationRepository):
    """SQLAlchemy implementation of MedicationRepository."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def save(self, medication: Medication) -> Medication:
        """Persist medication to database."""
        model = self._to_model(medication)
        self._session.merge(model)
        self._session.flush()
        return self._to_entity(model)

    def find_by_id(self, medication_id: UUID) -> Optional[Medication]:
        """Find medication by ID."""
        model = self._session.query(MedicationModel).filter(
            MedicationModel.id == medication_id
        ).first()
        return self._to_entity(model) if model else None

    def find_by_patient(self, patient_id: UUID) -> list[Medication]:
        """Find all medications for a specific patient."""
        models = self._session.query(MedicationModel).filter(
            MedicationModel.patient_id == patient_id
        ).order_by(MedicationModel.created_at.desc()).all()
        return [self._to_entity(m) for m in models]

    def find_active_by_patient(self, patient_id: UUID) -> list[Medication]:
        """Find all active medications for a specific patient."""
        models = self._session.query(MedicationModel).filter(
            MedicationModel.patient_id == patient_id,
            MedicationModel.is_active == True,
        ).order_by(MedicationModel.created_at.desc()).all()
        return [self._to_entity(m) for m in models]

    def delete(self, medication_id: UUID) -> None:
        """Delete medication by ID."""
        self._session.query(MedicationModel).filter(
            MedicationModel.id == medication_id
        ).delete()

    @staticmethod
    def _to_model(medication: Medication) -> MedicationModel:
        """Convert domain entity to database model."""
        return MedicationModel(
            id=medication.id,
            patient_id=medication.patient_id,
            name=medication.name,
            dosage=medication.dosage,
            frequency=medication.frequency,
            schedule_times=medication.schedule_times,
            start_date=medication.start_date,
            end_date=medication.end_date,
            instructions=medication.instructions,
            is_active=medication.is_active,
            created_at=medication.created_at,
            updated_at=medication.updated_at,
        )

    @staticmethod
    def _to_entity(model: MedicationModel) -> Medication:
        """Convert database model to domain entity."""
        return Medication(
            id=model.id,
            patient_id=model.patient_id,
            name=model.name,
            dosage=model.dosage,
            frequency=model.frequency,
            schedule_times=model.schedule_times,
            start_date=model.start_date,
            end_date=model.end_date,
            instructions=model.instructions,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )
