## 2024-05-16 - Hide decorative emojis in buttons
**Learning:** Decorative emojis within interactive elements like buttons and links are unnecessarily read aloud by screen readers, increasing cognitive load for visually impaired users.
**Action:** Always wrap decorative emojis in `<span aria-hidden="true">` to hide them from assistive technologies.