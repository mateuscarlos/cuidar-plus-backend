# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-23 - Critical Auth Bypass in Insurer Routes
**Vulnerability:** The endpoints in `insurer_routes.py` (e.g., `list_insurers`, `create_insurer`, `get_insurer`, `update_insurer`, `delete_insurer`) were missing authentication checks, allowing public access.
**Learning:** In a clean architecture, missing `@require_auth` decorators at the presentation layer (blueprint routes) exposes sensitive API endpoints, even if backend repositories and use-cases are secure.
**Prevention:** Always explicitly apply `@require_auth` and role-based decorators to all route handlers dealing with sensitive data or administrative functions.
