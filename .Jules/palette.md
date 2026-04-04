## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.
## 2024-05-23 - Decorative Emoji Accessibility & Focus States
**Learning:** Decorative emojis in interactive elements (like buttons or links) can disrupt the screen reader experience by being read aloud literally (e.g., "Page facing up API Documentation"). Additionally, the default `:focus` state can trigger unsightly focus rings for mouse clicks.
**Action:** Always wrap purely decorative emojis in `<span aria-hidden="true">` to hide them from assistive technologies. Use the `:focus-visible` pseudo-class instead of `:focus` to provide clear focus indicators for keyboard navigation while keeping the UI clean for mouse users.
