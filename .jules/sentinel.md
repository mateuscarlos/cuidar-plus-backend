# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-25 - Critical Privilege Escalation in User Creation
**Vulnerability:** The `create_user` endpoint in `user_routes.py` was completely unauthenticated, allowing any unauthenticated user to create new users, including those with `admin` privileges.
**Learning:** The user creation endpoint is a prime target for privilege escalation attacks and requires strict role-based access control.
**Prevention:** Always ensure that administrative operations are protected with both `@require_auth` and `@require_role("admin")` decorators on the route handler.
