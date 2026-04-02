## 2024-04-02 - Hide decorative emojis from screen readers
**Learning:** Decorative emojis within interactive elements like buttons and links can create unnecessary cognitive load for screen reader users by reading aloud the emoji descriptions (e.g., "page facing up", "beating heart") alongside the actual link text.
**Action:** Wrap decorative emojis within links or buttons in a `<span aria-hidden="true">` to explicitly hide them from assistive technologies.
