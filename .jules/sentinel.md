# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.
## 2024-03-29 - Fixed Exception Information Leakage
**Vulnerability:** Many REST API routes were returning `str(e)` in JSON responses within broad `except Exception:` blocks, exposing internal stack traces, database schema details, and unhandled system errors to the client.
**Learning:** Returning `str(e)` in generic exception handlers creates a CWE-209 Information Exposure risk. This pattern was widespread across multiple route files (e.g., `user_routes.py`, `reports_routes.py`, etc.).
**Prevention:** Always use generic, user-safe error messages for unhandled exceptions (e.g., "Internal server error") in catch-all exception blocks, and log the detailed exception server-side instead.
