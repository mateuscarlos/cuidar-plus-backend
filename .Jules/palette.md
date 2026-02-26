## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.

## 2026-02-26 - Dark Mode in Single-File Flask Templates
**Learning:** Implementing dark mode in embedded CSS requires extracting hardcoded colors to CSS variables in :root first, then overriding them in a @media (prefers-color-scheme: dark) block.
**Action:** Always refactor hardcoded colors to CSS variables before adding theme support to maintain clean and maintainable styles.
