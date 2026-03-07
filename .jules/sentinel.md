# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-03-07 - Missing Authentication on Inventory and Patient Routes
**Vulnerability:** Several sensitive endpoints in `inventory_routes.py`, `inventory_item_routes.py`, and `patient_routes.py` were fully accessible without any authentication checks, allowing unauthorized data access and modification.
**Learning:** In a clean architecture structure where endpoints span multiple blueprints, it is easy to omit `@require_auth` decorators when initially stubbing out route handlers. Security requirements must be explicitly enforced at the presentation layer (blueprint routes).
**Prevention:** Add automated security integration tests for all newly registered blueprint routes to ensure they default to returning 401/403 when accessed unauthenticated. Use AST analysis or linters to flag any blueprint route lacking a `@require_auth` decorator unless explicitly whitelisted.
