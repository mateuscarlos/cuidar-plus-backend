## 2024-05-16 - Hide Decorative Emojis from Screen Readers
**Learning:** Decorative emojis used as icons inside interactive elements (like buttons or links) are read aloud by screen readers, which adds unnecessary cognitive load and auditory clutter for users relying on assistive technologies.
**Action:** Always wrap purely decorative emojis in a `<span aria-hidden="true">` tag so that screen readers skip them, keeping the focus on the actionable text.
