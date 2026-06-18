"""Medication Routes."""
from datetime import datetime, time
from uuid import UUID

from flask import Blueprint, jsonify, request

from src.application.use_cases.medications.create_medication import (
    CreateMedicationInput,
    CreateMedicationUseCase,
)
from src.application.use_cases.medications.deactivate_medication import DeactivateMedicationUseCase
from src.application.use_cases.medications.list_medications import ListMedicationsByPatientUseCase
from src.application.use_cases.medications.update_medication import (
    UpdateMedicationInput,
    UpdateMedicationUseCase,
)
from src.domain.services.medication_scheduler import MedicationScheduler
from src.infrastructure.database.session import get_db_context
from src.infrastructure.repositories.sqlalchemy_medication_repository import (
    SQLAlchemyMedicationRepository,
)
from src.infrastructure.repositories.sqlalchemy_patient_repository import (
    SQLAlchemyPatientRepository,
)
from src.presentation.api.middlewares.auth_middleware import require_auth
from src.shared.exceptions.application_exception import ApplicationException

medication_bp = Blueprint("medications", __name__, url_prefix="/api/v1/medications")


@medication_bp.route("/patient/<patient_id>", methods=["GET"])
@require_auth
def list_medications_by_patient(patient_id: str):
    """
    List all medications for a patient.

    Query params:
      active_only=true  — return only active medications (default: false)
    """
    try:
        patient_uuid = UUID(patient_id)
        active_only = request.args.get("active_only", "false").lower() == "true"

        with get_db_context() as session:
            medication_repo = SQLAlchemyMedicationRepository(session)
            patient_repo = SQLAlchemyPatientRepository(session)
            use_case = ListMedicationsByPatientUseCase(medication_repo, patient_repo)
            output = use_case.execute(patient_uuid, active_only=active_only)

            return jsonify({
                "medications": [
                    {
                        "id": str(m.id),
                        "patient_id": str(m.patient_id),
                        "name": m.name,
                        "dosage": m.dosage,
                        "frequency": m.frequency,
                        "schedule_times": [t.isoformat() for t in m.schedule_times],
                        "start_date": m.start_date.isoformat(),
                        "end_date": m.end_date.isoformat() if m.end_date else None,
                        "instructions": m.instructions,
                        "is_active": m.is_active,
                    }
                    for m in output.medications
                ],
                "total": output.total,
            }), 200

    except ApplicationException as e:
        return jsonify({"error": e.message, "code": e.code}), 404
    except ValueError:
        return jsonify({"error": "Invalid patient ID format"}), 400
    except Exception:
        return jsonify({"error": "Internal server error"}), 500


@medication_bp.route("/", methods=["POST"])
@require_auth
def create_medication():
    """
    Create a new medication for a patient.

    Request body:
    {
        "patient_id": "...",
        "name": "Metformina",
        "dosage": "500mg",
        "frequency": "twice_daily",
        "schedule_times": ["08:00", "20:00"],
        "start_date": "2026-01-01T00:00:00",
        "end_date": "2026-06-01T00:00:00",  // optional
        "instructions": "Tomar com refeição"  // optional
    }
    """
    try:
        data = request.get_json()
        required = ["patient_id", "name", "dosage", "frequency", "schedule_times", "start_date"]
        if not all(f in data for f in required):
            return jsonify({"error": "Missing required fields", "required": required}), 400

        schedule_times = [
            datetime.strptime(t, "%H:%M").time() for t in data["schedule_times"]
        ]
        start_date = datetime.fromisoformat(data["start_date"])
        end_date = datetime.fromisoformat(data["end_date"]) if data.get("end_date") else None

        input_dto = CreateMedicationInput(
            patient_id=UUID(data["patient_id"]),
            name=data["name"],
            dosage=data["dosage"],
            frequency=data["frequency"],
            schedule_times=schedule_times,
            start_date=start_date,
            end_date=end_date,
            instructions=data.get("instructions"),
        )

        with get_db_context() as session:
            medication_repo = SQLAlchemyMedicationRepository(session)
            patient_repo = SQLAlchemyPatientRepository(session)
            scheduler = MedicationScheduler()
            use_case = CreateMedicationUseCase(medication_repo, patient_repo, scheduler)
            output = use_case.execute(input_dto)

            return jsonify({
                "id": str(output.id),
                "patient_id": str(output.patient_id),
                "name": output.name,
                "dosage": output.dosage,
                "frequency": output.frequency,
                "warnings": output.warnings,
            }), 201

    except ApplicationException as e:
        return jsonify({"error": e.message, "code": e.code}), 400
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception:
        return jsonify({"error": "Internal server error"}), 500


@medication_bp.route("/<medication_id>", methods=["PATCH"])
@require_auth
def update_medication(medication_id: str):
    """
    Update an existing medication.

    Request body (all fields optional):
    {
        "name": "...",
        "dosage": "...",
        "frequency": "daily",
        "schedule_times": ["09:00"],
        "end_date": "2026-12-31T00:00:00",
        "instructions": "..."
    }
    """
    try:
        data = request.get_json() or {}
        med_uuid = UUID(medication_id)

        schedule_times = None
        if "schedule_times" in data:
            schedule_times = [datetime.strptime(t, "%H:%M").time() for t in data["schedule_times"]]

        end_date = None
        if "end_date" in data and data["end_date"]:
            end_date = datetime.fromisoformat(data["end_date"])

        input_dto = UpdateMedicationInput(
            medication_id=med_uuid,
            name=data.get("name"),
            dosage=data.get("dosage"),
            frequency=data.get("frequency"),
            schedule_times=schedule_times,
            end_date=end_date,
            instructions=data.get("instructions"),
        )

        with get_db_context() as session:
            medication_repo = SQLAlchemyMedicationRepository(session)
            use_case = UpdateMedicationUseCase(medication_repo)
            output = use_case.execute(input_dto)

            return jsonify({
                "id": str(output.id),
                "patient_id": str(output.patient_id),
                "name": output.name,
                "dosage": output.dosage,
                "frequency": output.frequency,
                "is_active": output.is_active,
            }), 200

    except ApplicationException as e:
        return jsonify({"error": e.message, "code": e.code}), 404
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception:
        return jsonify({"error": "Internal server error"}), 500


@medication_bp.route("/<medication_id>", methods=["DELETE"])
@require_auth
def deactivate_medication(medication_id: str):
    """Deactivate (soft-delete) a medication."""
    try:
        med_uuid = UUID(medication_id)

        with get_db_context() as session:
            medication_repo = SQLAlchemyMedicationRepository(session)
            use_case = DeactivateMedicationUseCase(medication_repo)
            use_case.execute(med_uuid)

            return jsonify({"message": "Medication deactivated successfully"}), 200

    except ApplicationException as e:
        return jsonify({"error": e.message, "code": e.code}), 404
    except ValueError:
        return jsonify({"error": "Invalid medication ID format"}), 400
    except Exception:
        return jsonify({"error": "Internal server error"}), 500
