# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-24 - Unauthenticated Patient Routes
**Vulnerability:** The `patient_routes.py` endpoints were completely missing `@require_auth`, exposing PII (CPF, address, phone) to unauthenticated users.
**Learning:** Similar to the previous user routes issue, new route files must be audited for security decorators before merging.
**Prevention:** Added `@require_auth` to all patient routes and added a regression test `tests/integration/test_patient_routes_security.py`.
