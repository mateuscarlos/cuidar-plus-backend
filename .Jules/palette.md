## 2025-02-23 - Emoji Accessibility in Buttons
**Learning:** Emojis in buttons or links (like 📄 or 💓) are read aloud literally by screen readers (e.g., "page facing up", "beating heart"), which can confuse or annoy users, especially if the text next to it already explains the purpose.
**Action:** Wrap decorative emojis in `<span aria-hidden="true">` and provide a clear `aria-label` on the parent interactive element to ensure a clean, meaningful experience for screen reader users.

## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.
