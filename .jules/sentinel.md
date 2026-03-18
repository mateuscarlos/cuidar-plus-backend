# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-18 - [Fix missing authentication on API routes]
**Vulnerability:** Multiple API routes (`inventory_routes.py`, `insurer_routes.py`, `inventory_item_routes.py`, `provider_routes.py`) were exposing data without requiring authentication due to missing decorators, resulting in unauthenticated access to sensitive system records.
**Learning:** In a Flask application built with Clean Architecture, explicitly decorating the presentation layer endpoint methods with auth middleware decorators (e.g. `@require_auth`) is necessary as the application routes do not apply a global blueprint-level authentication middleware automatically.
**Prevention:** Always verify that newly created routes or modified route files explicitly import and apply the `@require_auth` decorator at the Flask Blueprint level unless the route is explicitly intended for public access. Always write a security unit test to verify that the route returns 401 Unauthorized for unauthenticated requests.
