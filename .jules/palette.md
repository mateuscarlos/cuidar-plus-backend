## 2024-03-26 - Add aria-hidden to decorative emojis
**Learning:** Decorative emojis inside interactive elements (like `<a>` or `<button>`) are read aloud by screen readers, which can add unnecessary cognitive load to users relying on assistive technologies.
**Action:** Wrap decorative emojis inside `<span aria-hidden="true">` to hide them from assistive technologies while keeping them visible to sighted users.
