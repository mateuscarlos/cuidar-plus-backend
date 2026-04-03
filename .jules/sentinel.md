# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.
## 2024-05-24 - Critical Auth Bypass in Patient Routes
**Vulnerability:** The patient endpoints (`list_all_patients`, `create_patient`, and `list_patients_by_caregiver`) in `src/presentation/api/v1/routes/patient_routes.py` were missing the `@require_auth` authentication decorator, allowing unauthenticated access to highly sensitive PII/PHI.
**Learning:** Security decorators must be manually applied to every single route handling sensitive data, as the application's clean architecture does not automatically enforce authentication at the blueprint level.
**Prevention:** Implement a global routing check in CI or use a default-deny middleware approach to ensure all routes require authentication unless explicitly marked public.
