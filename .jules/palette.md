## 2024-05-20 - Hide decorative emojis from screen readers
**Learning:** Decorative emojis within interactive elements (like buttons and links) are often read aloud by screen readers, which adds unnecessary noise and reduces cognitive load for visually impaired users.
**Action:** Always wrap decorative emojis inside interactive elements with `<span aria-hidden="true">` to hide them from assistive technologies.
