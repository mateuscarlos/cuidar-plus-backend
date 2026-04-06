
## 2025-04-06 - Improve accessibility for index page
**Learning:** Decorative emojis in interactive elements (like buttons) must be hidden from screen readers using `aria-hidden="true"` to reduce cognitive load. Also, using `:focus-visible` instead of `:focus` preserves strong visual indicators for keyboard users without adding ugly outlines for mouse users.
**Action:** Always wrap emojis in `<span aria-hidden="true">` when used decoratively, and prefer `:focus-visible` for focus states on interactive elements.
