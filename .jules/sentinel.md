# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.
## 2024-06-13 - [Fix Missing Authentication on Sensitive API Endpoints]
**Vulnerability:** Several endpoints across multiple API routes (`reports_routes.py`, `provider_routes.py`, `inventory_routes.py`, `inventory_item_routes.py`, `insurer_routes.py`, `patient_routes.py`) were lacking the `@require_auth` decorator, making them publicly accessible without authentication.
**Learning:** In Flask Blueprint routes, missing `@require_auth` decorators lead to complete auth bypass. This happens easily when developers forget to add the decorator to new endpoints, especially when not enforced by testing or routing infrastructure defaults. The `@route` decorator must be the outermost decorator.
**Prevention:** Ensure that all blueprint routes interacting with sensitive data or administrative functions (e.g., GET, POST, PUT, DELETE endpoints) have `@require_auth` explicitly applied below the `@route` decorator. Add integration tests (like those in `test_auth_security.py` or `test_user_routes_security.py`) to assert that protected routes return a `401 Unauthorized` for unauthenticated requests.
