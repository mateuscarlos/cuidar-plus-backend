# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-03-17 - [Missing Authentication on Reports Routes]
**Vulnerability:** Multiple endpoints in `src/presentation/api/v1/routes/reports_routes.py` (and potentially other route files) were lacking the `@require_auth` decorator, making sensitive aggregated system data (patients, medications, appointments) accessible without authentication.
**Learning:** In a Flask application using Blueprints and a custom authentication middleware, route handlers must explicitly be decorated with `@require_auth` to enforce security. The absence of this decorator defaults to public access.
**Prevention:** Ensure all new and existing routes handling sensitive data or operations are decorated with `@require_auth` and, if necessary, `@require_role`. Regularly review route definitions and implement automated integration tests to verify authentication requirements on all API endpoints.
