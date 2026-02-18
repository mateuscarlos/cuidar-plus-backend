# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-23 - Privilege Escalation in User Creation
**Vulnerability:** The `create_user` endpoint was unprotected and allowed arbitrary role assignment (Mass Assignment), enabling privilege escalation to 'admin'.
**Learning:** Endpoints that create resources with privileges (like roles) must be strictly controlled and protected, especially when using DTOs that map directly to entity fields.
**Prevention:** Apply `@require_auth` and `@require_role` to administrative endpoints. Ensure that public registration endpoints (if any) cannot set sensitive fields like `role`.
