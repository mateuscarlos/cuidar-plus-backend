"""Appointment Routes."""
from datetime import datetime
from uuid import UUID

from flask import Blueprint, jsonify, request

from src.application.use_cases.appointments.create_appointment import (
    CreateAppointmentInput,
    CreateAppointmentUseCase,
)
from src.application.use_cases.appointments.list_appointments import (
    ListAppointmentsByPatientUseCase,
)
from src.application.use_cases.appointments.update_appointment import (
    UpdateAppointmentInput,
    UpdateAppointmentUseCase,
)
from src.infrastructure.database.session import get_db_context
from src.infrastructure.repositories.sqlalchemy_appointment_repository import (
    SQLAlchemyAppointmentRepository,
)
from src.infrastructure.repositories.sqlalchemy_patient_repository import (
    SQLAlchemyPatientRepository,
)
from src.presentation.api.middlewares.auth_middleware import require_auth
from src.shared.exceptions.application_exception import ApplicationException

appointment_bp = Blueprint("appointments", __name__, url_prefix="/api/v1/appointments")


@appointment_bp.route("/patient/<patient_id>", methods=["GET"])
@require_auth
def list_appointments_by_patient(patient_id: str):
    """
    List appointments for a patient.

    Query params:
      upcoming=true  — return only future scheduled appointments (default: false)
    """
    try:
        patient_uuid = UUID(patient_id)
        upcoming_only = request.args.get("upcoming", "false").lower() == "true"

        with get_db_context() as session:
            appointment_repo = SQLAlchemyAppointmentRepository(session)
            patient_repo = SQLAlchemyPatientRepository(session)
            use_case = ListAppointmentsByPatientUseCase(appointment_repo, patient_repo)
            output = use_case.execute(patient_uuid, upcoming_only=upcoming_only)

            return jsonify({
                "appointments": [
                    {
                        "id": str(a.id),
                        "patient_id": str(a.patient_id),
                        "title": a.title,
                        "description": a.description,
                        "appointment_date": a.appointment_date.isoformat(),
                        "duration_minutes": a.duration_minutes,
                        "location": a.location,
                        "doctor_name": a.doctor_name,
                        "specialty": a.specialty,
                        "status": a.status,
                    }
                    for a in output.appointments
                ],
                "total": output.total,
            }), 200

    except ApplicationException as e:
        return jsonify({"error": e.message, "code": e.code}), 404
    except ValueError:
        return jsonify({"error": "Invalid patient ID format"}), 400
    except Exception:
        return jsonify({"error": "Internal server error"}), 500


@appointment_bp.route("/", methods=["POST"])
@require_auth
def create_appointment():
    """
    Schedule a new appointment for a patient.

    Request body:
    {
        "patient_id": "...",
        "title": "Consulta Cardiologista",
        "appointment_date": "2026-07-15T10:00:00",
        "duration_minutes": 60,
        "location": "Hospital das Clínicas - Sala 301",
        "description": "Retorno semestral",          // optional
        "doctor_name": "Dr. João Silva",              // optional
        "specialty": "Cardiologia"                    // optional
    }
    """
    try:
        data = request.get_json()
        required = ["patient_id", "title", "appointment_date", "duration_minutes", "location"]
        if not all(f in data for f in required):
            return jsonify({"error": "Missing required fields", "required": required}), 400

        appointment_date = datetime.fromisoformat(data["appointment_date"])

        input_dto = CreateAppointmentInput(
            patient_id=UUID(data["patient_id"]),
            title=data["title"],
            appointment_date=appointment_date,
            duration_minutes=int(data["duration_minutes"]),
            location=data["location"],
            description=data.get("description"),
            doctor_name=data.get("doctor_name"),
            specialty=data.get("specialty"),
        )

        with get_db_context() as session:
            appointment_repo = SQLAlchemyAppointmentRepository(session)
            patient_repo = SQLAlchemyPatientRepository(session)
            use_case = CreateAppointmentUseCase(appointment_repo, patient_repo)
            output = use_case.execute(input_dto)

            return jsonify({
                "id": str(output.id),
                "patient_id": str(output.patient_id),
                "title": output.title,
                "appointment_date": output.appointment_date.isoformat(),
                "duration_minutes": output.duration_minutes,
                "location": output.location,
                "status": output.status,
            }), 201

    except ApplicationException as e:
        return jsonify({"error": e.message, "code": e.code}), 400
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception:
        return jsonify({"error": "Internal server error"}), 500


@appointment_bp.route("/<appointment_id>", methods=["PATCH"])
@require_auth
def update_appointment(appointment_id: str):
    """
    Update, complete, cancel or reschedule an appointment.

    Request body (all fields optional):
    {
        "action": "complete" | "cancel" | "reschedule",
        "title": "...",
        "description": "...",
        "appointment_date": "2026-08-01T14:00:00",  // required for reschedule
        "duration_minutes": 30,
        "location": "...",
        "doctor_name": "...",
        "specialty": "..."
    }
    """
    try:
        data = request.get_json() or {}
        appt_uuid = UUID(appointment_id)

        appointment_date = None
        if "appointment_date" in data and data["appointment_date"]:
            appointment_date = datetime.fromisoformat(data["appointment_date"])

        input_dto = UpdateAppointmentInput(
            appointment_id=appt_uuid,
            title=data.get("title"),
            description=data.get("description"),
            appointment_date=appointment_date,
            duration_minutes=data.get("duration_minutes"),
            location=data.get("location"),
            doctor_name=data.get("doctor_name"),
            specialty=data.get("specialty"),
            action=data.get("action"),
        )

        with get_db_context() as session:
            appointment_repo = SQLAlchemyAppointmentRepository(session)
            use_case = UpdateAppointmentUseCase(appointment_repo)
            output = use_case.execute(input_dto)

            return jsonify({
                "id": str(output.id),
                "patient_id": str(output.patient_id),
                "title": output.title,
                "appointment_date": output.appointment_date.isoformat(),
                "status": output.status,
            }), 200

    except ApplicationException as e:
        return jsonify({"error": e.message, "code": e.code}), 404
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception:
        return jsonify({"error": "Internal server error"}), 500


@appointment_bp.route("/<appointment_id>", methods=["DELETE"])
@require_auth
def delete_appointment(appointment_id: str):
    """Hard-delete an appointment."""
    try:
        appt_uuid = UUID(appointment_id)

        with get_db_context() as session:
            appointment_repo = SQLAlchemyAppointmentRepository(session)
            appointment = appointment_repo.find_by_id(appt_uuid)
            if not appointment:
                return jsonify({"error": "Appointment not found", "code": "APPOINTMENT_NOT_FOUND"}), 404
            appointment_repo.delete(appt_uuid)

            return jsonify({"message": "Appointment deleted successfully"}), 200

    except ValueError:
        return jsonify({"error": "Invalid appointment ID format"}), 400
    except Exception:
        return jsonify({"error": "Internal server error"}), 500
