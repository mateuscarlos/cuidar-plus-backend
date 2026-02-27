# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-24 - Unauthenticated Admin User Creation
**Vulnerability:** The `create_user` endpoint (`POST /api/v1/users/`) in `user_routes.py` was missing `@require_auth` and `@require_role('admin')` decorators, allowing unauthenticated users to create admin accounts.
**Learning:** Critical administrative functions must be explicitly protected. Default blueprint configuration does not automatically apply security.
**Prevention:** Audit all POST/PUT/DELETE endpoints for presence of auth decorators, especially those that modify system state or permissions.
