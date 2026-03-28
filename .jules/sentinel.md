# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-18 - Privilege Escalation via Unprotected User Creation Endpoint
**Vulnerability:** The user creation endpoint (`POST /api/v1/users/` in `user_routes.py`) was completely unprotected, lacking both authentication and authorization checks. Because it accepted a `role` field in the payload, any unauthenticated attacker could create a new user account with arbitrary privileges, including `admin`.
**Learning:** Even if an endpoint's primary purpose seems like "registration" or "initialization", it must be secured if it can assign sensitive properties like user roles. In systems where registration isn't public, user creation must be strictly restricted to authenticated administrators.
**Prevention:** Apply strict `@require_auth` and `@require_role("admin")` to any user creation or modification endpoint that can alter roles or privileges.
