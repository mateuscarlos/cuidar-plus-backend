# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2026-03-01 - Fix authorization bypass in user creation endpoint
**Vulnerability:** The `POST /api/v1/users/` endpoint lacked any authentication or role checks, allowing anyone to create new admin users.
**Learning:** Any endpoint that mutates state, especially user creation, must be protected by default to prevent unauthorized access and privilege escalation.
**Prevention:** Always apply `@require_auth` and `@require_role('admin')` to administrative endpoints that create or modify critical system entities.
