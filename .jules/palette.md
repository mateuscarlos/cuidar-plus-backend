## 2024-03-24 - Wrap decorative emojis in aria-hidden spans
**Learning:** Decorative emojis inside interactive elements like buttons and links are redundantly read by screen readers (e.g., "page facing up API Documentation"), increasing cognitive load for visually impaired users.
**Action:** Always wrap purely decorative emojis within `<span aria-hidden="true">` to hide them from assistive technologies, ensuring the screen reader reads only the meaningful link or button text.
