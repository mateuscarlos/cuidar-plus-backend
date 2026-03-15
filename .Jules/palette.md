## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.

## 2025-02-28 - Emoji accessibility
**Learning:** Emojis inside buttons need to be wrapped in `<span aria-hidden="true">` to prevent screen readers from reading the literal emoji descriptions (e.g. "Page with text"), and the parent element needs an `aria-label` attribute (e.g. `aria-label="API Documentation"`) to provide clear context for screen reader users.
**Action:** Always wrap emojis in `<span aria-hidden="true">` when used in interactive elements, and add descriptive `aria-label` attributes to the parent element.
