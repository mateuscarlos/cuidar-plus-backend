# Sentinel's Journal

## 2024-05-23 - Critical Auth Bypass in User Routes
**Vulnerability:** The `list_users` and `get_user` endpoints in `user_routes.py` were missing authentication checks.
**Learning:** Even with a clean architecture, missing decorators on the presentation layer can expose sensitive data.
**Prevention:** Always verify that route handlers dealing with sensitive data (PII) have `@require_auth` applied.

## 2024-05-24 - Widespread Information Leakage in Error Responses
**Vulnerability:** Internal exception details were consistently leaked to the client via `str(e)` in JSON error responses across multiple API routes (e.g., `provider_routes.py`, `reports_routes.py`, `inventory_item_routes.py`) and middlewares (`error_handler.py`, `auth_middleware.py`). This can expose sensitive internal system details, stack traces, or database schema information to potential attackers.
**Learning:** Returning raw exception strings directly to the API consumer is a common anti-pattern that violates the "fail securely" principle and aids reconnaissance.
**Prevention:** Always log the actual exception details internally using a robust logging framework, and return a sanitized, generic error message (e.g., "Internal server error") to the client. Update `except Exception as e:` blocks to `except Exception:` when the exception instance `e` is no longer needed to prevent unused variable warnings.
