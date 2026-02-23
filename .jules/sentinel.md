# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-24 - Admin Creation Bypass
**Vulnerability:** The `create_user` endpoint was completely public and allowed setting arbitrary roles (including 'admin') in the request body.
**Learning:** Endpoints intended for administrative use (user creation) must be explicitly secured, even if they seem like "registration" endpoints. Default deny should be the standard.
**Prevention:** Apply `@require_auth` and `@require_role` to all user management endpoints. Do not rely on implicit protection or obscurity.
