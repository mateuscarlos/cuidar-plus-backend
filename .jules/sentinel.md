# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-22 - Missing Authentication Decorators on Sensitive API Routes
**Vulnerability:** Several Flask Blueprint API routes handling sensitive information and core business functionality (e.g., `patient_routes`, `inventory_item_routes`, `provider_routes`, `reports_routes`, `inventory_routes`) lacked the `@require_auth` decorator completely. This allowed complete unauthenticated access to these endpoints, bypassing the security model entirely.
**Learning:** In Flask Blueprints, while some routes had `@require_auth`, relying on individual developers to manually apply the decorator to every new route is error-prone. A single missing decorator exposes the route immediately.
**Prevention:** Consider implementing authentication at the Blueprint registration level (e.g., using a `before_request` hook or middleware on the blueprint itself) rather than relying exclusively on per-route decorators to enforce a "secure by default" posture.
