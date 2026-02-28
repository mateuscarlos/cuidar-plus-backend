# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2025-02-28 - [Critical] Unauthenticated Admin User Creation
**Vulnerability:** The `POST /api/v1/users/` endpoint allowed unauthenticated, unauthorized users to create new users with arbitrary roles, including 'admin'.
**Learning:** This exposes a significant gap in the application's security architecture where powerful endpoints were not correctly protected with authentication and role requirements decorators. A regression test `test_create_user_vulnerability.py` confirmed the endpoint was publicly accessible.
**Prevention:** Always apply the `@require_auth` and `@require_role('admin')` decorators to any endpoint handling sensitive system administration functions such as creating highly privileged accounts. Write unit/integration tests confirming that unauthorized access returns a 401/403.
