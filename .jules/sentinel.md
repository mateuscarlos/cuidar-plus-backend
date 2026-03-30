# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-24 - High Auth Bypass in Insurer Routes
**Vulnerability:** The endpoints in `insurer_routes.py` (including GET, POST, PUT, DELETE) were completely missing authentication checks, allowing unauthenticated access to sensitive insurer data and operations.
**Learning:** Missing `@require_auth` decorators on blueprint routes lead to complete auth bypass.
**Prevention:** Always ensure new blueprint routes interacting with sensitive data or administrative functions use `@require_auth`.
