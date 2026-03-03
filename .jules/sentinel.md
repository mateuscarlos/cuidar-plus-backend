# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-03-03 - [Missing Auth on PII Endpoints]
**Vulnerability:** Patient routes in `src/presentation/api/v1/routes/patient_routes.py` (e.g. `list_all_patients`, `create_patient`, `list_patients_by_caregiver`) lacked `@require_auth` decorators, exposing sensitive Patient Personally Identifiable Information (PII) to unauthenticated users.
**Learning:** Always apply authentication explicitly at the route level to protect endpoints dealing with sensitive data, even if inner service layers are isolated.
**Prevention:** Use `@require_auth` on all endpoints handling sensitive entities.
