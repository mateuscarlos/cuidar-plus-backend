# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.
## 2024-03-14 - Unauthenticated Admin User Creation
**Vulnerability:** The `POST /api/v1/users/` endpoint lacked authentication and authorization decorators (`@require_auth`, `@require_role('admin')`), allowing unauthenticated attackers to create admin or caregiver accounts, leading to a critical privilege escalation vulnerability.
**Learning:** In a Flask application using custom decorators for security, every sensitive endpoint must be explicitly protected. The absence of these decorators defaults the endpoint to public access.
**Prevention:** Always ensure new endpoints, especially those dealing with user creation or modification, have explicit `@require_auth` and appropriate `@require_role` decorators applied. Add integration tests specifically verifying unauthenticated access is rejected (e.g., expecting a 401/403 response).
