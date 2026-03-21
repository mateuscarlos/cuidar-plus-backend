# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.
## 2024-05-23 - Add Authentication and Authorization to `create_user` Endpoint
**Vulnerability:** The `POST /api/v1/users/` endpoint in `src/presentation/api/v1/routes/user_routes.py` lacked `@require_auth` and `@require_role('admin')` decorators, allowing unauthenticated users to create accounts and potentially escalate privileges (e.g., creating an admin account).
**Learning:** Endpoints in the presentation layer must explicitly enforce authentication and authorization via decorators, even if business logic exists in the application/domain layers.
**Prevention:** Always verify that sensitive endpoints, especially those creating users or modifying system state, have appropriate `@require_auth` and role-based decorators.
