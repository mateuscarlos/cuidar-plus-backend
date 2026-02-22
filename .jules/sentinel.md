# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-24 - Critical Auth Bypass in Inventory Routes
**Vulnerability:** The `list_inventory` and `list_inventory_by_patient` endpoints in `inventory_routes.py` were missing authentication checks, exposing PHI (medication data).
**Learning:** `src/presentation/api/v1/routes/inventory_routes.py` endpoints were entirely unprotected. Similar pattern to user routes.
**Prevention:** Audit all route files in `src/presentation/api/v1/routes/` to ensure `@require_auth` is present on all endpoints returning sensitive data. Use `tests/integration/test_inventory_security.py` pattern for verification.
