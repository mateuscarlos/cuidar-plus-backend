## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.

## 2024-05-24 - API Landing Page Dark Mode
**Learning:** Simple HTML API landing pages shouldn't ignore dark mode preferences. Adding `@media (prefers-color-scheme: dark)` provides a huge UX win with minimal CSS (just updating CSS variables) while improving accessibility for light-sensitive users.
**Action:** Include CSS variables for color tokens in basic HTML pages to make dark mode implementation trivial via `@media (prefers-color-scheme: dark)`.
