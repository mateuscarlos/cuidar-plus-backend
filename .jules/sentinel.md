# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-24 - Default Insecure Environment Configuration
**Vulnerability:** `FLASK_ENV` defaults to `development` in `src/config.py`, causing `require_auth` middleware to bypass authentication by default.
**Learning:** Default configuration values can severely compromise security if they enable development backdoors.
**Prevention:** Default configuration values should be secure by default (e.g., `FLASK_ENV="production"`). Explicitly opt-in to insecure modes only in local environments.
