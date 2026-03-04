# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2025-03-04 - Missing Authentication on Patient Routes
**Vulnerability:** The endpoints in `src/presentation/api/v1/routes/patient_routes.py` (`list_all_patients`, `create_patient`, `list_patients_by_caregiver`) were missing authentication checks.
**Learning:** Highly sensitive endpoints (PII) might lack proper decorator applications, emphasizing the need for robust automated checks and reviews for new endpoints on the presentation layer.
**Prevention:** Apply `@require_auth` securely on all presentation layer endpoints.
