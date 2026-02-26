# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-06-18 - Unprotected Patient PII Endpoints
**Vulnerability:** The `patient_routes.py` endpoints (`list_all_patients`, `create_patient`, `list_patients_by_caregiver`) were completely unprotected, exposing sensitive PII.
**Learning:** Initial boilerplate or new modules might be missing critical security decorators. V1 API routes seem prone to this pattern.
**Prevention:** Implement a mandatory check or linter rule to ensure all API routes have `@require_auth` or explicit `@public` decorator.
