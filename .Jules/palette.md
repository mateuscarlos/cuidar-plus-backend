## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.

## 2024-05-23 - Emojis in UI elements
**Learning:** Emojis used in UI elements (like buttons or links) can be read aloud by screen readers as literal descriptions (e.g., "page facing up", "beating heart"), which can be confusing and interrupt the flow.
**Action:** When using emojis for decorative purposes alongside text, hide them from screen readers using `<span aria-hidden="true">` and ensure the parent element has an appropriate `aria-label` or clear text content.
