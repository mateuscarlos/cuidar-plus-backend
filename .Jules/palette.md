## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.

## 2025-03-05 - Emojis in Links and Screen Readers
**Learning:** Screen readers announce literal emoji descriptions (e.g., "page facing up", "beating heart") which can be redundant and confusing when placed inside links that already have descriptive text.
**Action:** For accessibility, emojis in UI elements (like buttons or links) must be wrapped in `<span aria-hidden="true">` with a descriptive `aria-label` on the parent element to prevent screen readers from reading the literal emoji descriptions.
