# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-23 - Auth Bypass in API Routes
**Vulnerability:** Almost all sensitive API endpoints in the v1 routes were missing the `@require_auth` decorator, leading to an authentication bypass.
**Learning:** In Flask, omitting a decorator on a Blueprint route leaves it completely public, regardless of the API version or folder structure.
**Prevention:** Establish a default-deny pattern where all routes in a protected Blueprint are authenticated by default, or strictly verify that every new route explicitly includes `@require_auth`.
