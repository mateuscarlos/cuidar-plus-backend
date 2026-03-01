## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.

## 2025-03-01 - Emoji Accessibility in Buttons
**Learning:** Screen readers often announce emoji characters literally (e.g., "page facing up API Documentation" or "beating heart Health Check"), adding unnecessary verbosity or confusing context for interactive elements.
**Action:** Wrap emojis in `<span aria-hidden="true">` to hide them from assistive technologies, and add a descriptive `aria-label` to the parent interactive element (like `<a>` or `<button>`) to convey the true intent.
