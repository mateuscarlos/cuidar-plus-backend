## 2024-05-23 - Emoji Accessibility in Interactive Elements
**Learning:** Emojis used in interactive elements (like buttons or links) can be literal and confusing for screen readers if not properly hidden and labeled.
**Action:** Always wrap emojis in `<span aria-hidden="true">` and provide a descriptive `aria-label` on the parent interactive element to ensure screen readers announce the intended action.

## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.
