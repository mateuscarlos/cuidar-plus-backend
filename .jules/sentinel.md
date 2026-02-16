# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2026-02-16 - Critical Auth Missing in Patient Routes
**Vulnerability:** The `list_all_patients`, `create_patient`, and `list_patients_by_caregiver` endpoints in `patient_routes.py` were completely missing authentication checks, exposing sensitive PII.
**Learning:** Route endpoints for new resources often copy structure but miss security decorators. The `FLASK_ENV=development` auth bypass can mask these issues during local testing if not careful.
**Prevention:** Implement automated tests that scan for routes starting with `/api/v1/` and ensure they have `@require_auth` unless explicitly whitelisted.
