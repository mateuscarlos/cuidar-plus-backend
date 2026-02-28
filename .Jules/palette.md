## 2024-05-23 - Accessibility in API Landing Pages
**Learning:** Even simple API landing pages need accessible contrast ratios. Buttons using standard "nice blue" (#3498db) often fail WCAG AA for white text.
**Action:** Always check contrast ratios for buttons. Use darker blues like #1e6bb8 for better accessibility.

## 2024-05-23 - SQLAlchemy SQLite Compatibility
**Learning:** SQLAlchemy's `create_engine` throws TypeError if `pool_size` or `max_overflow` are passed when using SQLite, unlike Postgres.
**Action:** When configuring database connections in a mixed environment (Postgres prod / SQLite test), filter out pool arguments for SQLite.

## 2024-11-20 - Skip Link Keyboard Accessibility
**Learning:** Adding a "skip to main content" link at the very top of the page body is a critical pattern for keyboard users and screen readers, bypassing repetitive header navigation.
**Action:** Always include an off-screen, focusable skip link pointing to the `<main>` tag ID in HTML templates.

## 2024-11-20 - Emoji Icon Accessibility
**Learning:** Links or buttons containing emojis (like "📄" or "💓") can be confusing when read aloud by screen readers.
**Action:** Always provide descriptive `aria-label` attributes for links/buttons containing emojis to override the visual text for assistive technologies.
