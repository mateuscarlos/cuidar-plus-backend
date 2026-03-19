# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.
## 2026-03-19 - Missing Authentication on Reports Routes
**Vulnerability:** The endpoints `/api/v1/reports/`, `/api/v1/reports/summary`, and `/api/v1/reports/summary/start-date/...` lacked the `@require_auth` decorator, meaning they were completely open to unauthenticated users, exposing sensitive report data.
**Learning:** In a Flask Clean Architecture project, authentication must be explicitly enforced at the presentation layer (blueprint routes). The backend does not automatically secure endpoints unless decorators are applied.
**Prevention:** Always add `@require_auth` to sensitive blueprint endpoints. Add security integration tests (e.g., in `test_security_routes.py`) that verify proper auth responses (`401` or `403`) for all routes.
