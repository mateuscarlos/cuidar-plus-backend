# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2026-03-13 - [Missing Authentication on Patient Routes]
**Vulnerability:** The endpoints in `patient_routes.py` (and several other route files) were missing the `@require_auth` decorator, exposing sensitive PII data to unauthenticated requests.
**Learning:** In a Flask application using custom decorators for authentication, it's easy to forget to add the decorator to newly created endpoints. The presentation layer must explicitly apply `@require_auth` since the business/data layers may not inherently enforce web-tier authentication.
**Prevention:** Ensure all non-public endpoints use `@require_auth`. Implement integration tests that specifically assert `401 Unauthorized` for requests without tokens on all protected endpoints to prevent regressions.
