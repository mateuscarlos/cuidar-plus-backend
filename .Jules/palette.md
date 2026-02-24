## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.

## 2026-02-24 - Dark Mode for Single File Templates
**Learning:** For simple single-file HTML templates, extracting hardcoded colors into `:root` CSS variables and overriding them in `@media (prefers-color-scheme: dark)` is a clean, low-impact way to support dark mode without complex build tools or JS.
**Action:** Always start by refactoring hardcoded colors into semantic variables before implementing dark mode.
