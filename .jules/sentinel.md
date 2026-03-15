# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2025-02-18 - Critical Auth Bypass in Inventory Routes
**Vulnerability:** The `list_inventory` and `list_inventory_by_patient` endpoints in `inventory_routes.py` lacked authentication checks, exposing sensitive medication details.
**Learning:** It's vital to systematically review all API endpoints handling Personal Identifiable Information (PII) or Protected Health Information (PHI) to verify the presence of `@require_auth`.
**Prevention:** Incorporate a security step during endpoint creation or review to assert `@require_auth` is correctly applied.
