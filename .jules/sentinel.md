# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2025-03-05 - Privilege Escalation in User Creation
**Vulnerability:** The `POST /api/v1/users/` endpoint lacked authentication (`@require_auth`) and authorization (`@require_role("admin")`), allowing unauthenticated users to create arbitrary users, including full administrators.
**Learning:** Security decorators MUST be explicitly applied at the presentation layer (Blueprint route handlers) to prevent access bypasses, especially on sensitive routes that bootstrap accounts.
**Prevention:** During code review or route creation, verify that all sensitive endpoints specifically enforce both `@require_auth` and `@require_role` where administrative privileges are required.
