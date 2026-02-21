# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-24 - Unprotected User Creation Endpoint
**Vulnerability:** The `create_user` (POST /api/v1/users/) endpoint was missing `@require_auth` and `@require_role`, allowing unauthenticated users to create admin accounts (privilege escalation).
**Learning:** Endpoints that modify state, especially those creating users, must be strictly controlled. Relying on "obscurity" or assuming only admins will know the endpoint is dangerous.
**Prevention:** Audit all POST/PUT/DELETE endpoints for `@require_auth` and appropriate role restrictions. Use automated tests to verify unauthorized access is blocked.
