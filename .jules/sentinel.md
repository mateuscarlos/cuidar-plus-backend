# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-24 - Critical PII Leak in Patient Routes
**Vulnerability:** The `patient_routes.py` endpoints were completely unprotected, exposing all patient PII without authentication.
**Learning:** Flask Blueprints do not inherit authentication from the app; each route or the blueprint itself must be explicitly secured. Also, `FLASK_ENV=development` bypasses auth, making it critical to test security with `FLASK_ENV=production`.
**Prevention:** Use a global middleware or `before_request` hook on Blueprints to enforce auth by default, or implement strict linting/testing to ensure decorators are present.
