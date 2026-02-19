# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-24 - Critical Auth Bypass in Inventory Routes
**Vulnerability:** The `list_inventory` and `list_inventory_by_patient` endpoints in `inventory_routes.py` were missing `@require_auth`, exposing PHI.
**Learning:** `FLASK_ENV=development` defaults in `config.py` cause the auth middleware to bypass checks, leading to false negatives in security tests if not explicitly set to `production`.
**Prevention:** Always set `FLASK_ENV=production` when running security integration tests to ensure middleware logic is active.
