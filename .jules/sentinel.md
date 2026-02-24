# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2026-02-24 - Unauthenticated Admin Creation & Insecure Default Config
**Vulnerability:** The `create_user` endpoint in `user_routes.py` lacked `@require_auth` and `@require_role`, allowing anyone to create admin users. Additionally, `FLASK_ENV` defaulted to `development`, enabling an authentication bypass mechanism.
**Learning:** Default configuration values in `pydantic` settings can introduce critical security risks if they favor development convenience over production security.
**Prevention:** Default all security-critical configuration flags (like auth bypass) to `False` or "Secure" mode. Require explicit opt-in for insecure development features.
