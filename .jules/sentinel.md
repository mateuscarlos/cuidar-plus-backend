# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.
## 2025-02-28 - Unauthenticated User Creation Privilege Escalation
**Vulnerability:** The `POST /api/v1/users/` endpoint in `user_routes.py` lacked the `@require_auth` and `@require_role('admin')` decorators, allowing unauthenticated attackers to create users with arbitrary roles, including admin roles.
**Learning:** In a Flask/Clean Architecture application, relying solely on repository or use-case layers for security is insufficient. All route handlers (Blueprint endpoints) that handle sensitive actions, such as user creation, must explicitly enforce authentication and authorization via decorators at the presentation layer to prevent access bypasses.
**Prevention:** Always verify that newly created endpoints handling sensitive data or actions, especially resource creation, include the appropriate `@require_auth` and `@require_role` decorators. Incorporate integration tests specifically designed to test endpoints without authentication to catch such vulnerabilities early.
