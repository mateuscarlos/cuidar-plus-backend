## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.

## 2026-02-22 - Dark Mode for Static Templates
**Learning:** Legacy static templates can easily support dark mode by refactoring hardcoded colors into CSS variables and using the `@media (prefers-color-scheme: dark)` query.
**Action:** When adding dark mode to existing templates, first extract all colors to `:root` variables, then override them in the media query. This avoids duplicating CSS rules and ensures consistency.
