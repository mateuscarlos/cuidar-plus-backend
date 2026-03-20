# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.
## 2024-03-20 - Missing Authentication on User Creation Endpoint
**Vulnerability:** The POST `/api/v1/users/` endpoint (user creation) was missing `@require_auth` and `@require_role('admin')` decorators, allowing unauthenticated attackers to create user accounts with any role (e.g., admin privilege escalation).
**Learning:** In a Flask application using custom authorization decorators (`@require_auth`, `@require_role`), standard setup or boilerplate copy-pasting may unintentionally omit authorization checks, exposing critical creation endpoints to unauthenticated users. The presentation layer must explicitly enforce these checks.
**Prevention:** Every endpoint handler must be verified for the required decorators at the presentation layer. In integration tests targeting routes, default requests without authorization headers should assert a `401 Unauthorized` status code.
