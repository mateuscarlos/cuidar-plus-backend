## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.

## 2024-05-23 - Accessibility of Emojis
**Learning:** Screen readers might read out the literal description of emojis, which can be confusing in certain contexts, especially on buttons or links.
**Action:** Wrap emojis in `<span aria-hidden="true">` to hide them from screen readers, and provide a clear `aria-label` to the parent interactive element.
