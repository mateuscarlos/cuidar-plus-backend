## 2025-02-18 - Hide decorative emojis from screen readers in link text
**Learning:** Decorative emojis placed inside interactive elements (like buttons or links) can add cognitive load and confusion for screen reader users when read aloud out of context (e.g., reading "Document with text API Documentation" instead of just "API Documentation").
**Action:** Always wrap decorative or purely visual emojis inside interactive elements within a `<span aria-hidden="true">` tag to hide them from assistive technologies while preserving their visual appearance.
