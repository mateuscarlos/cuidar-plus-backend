## 2025-03-23 - Decorative Emoji Accessibility
**Learning:** Screen readers will unnecessarily read out decorative emojis (like "page facing up" for 📄) embedded within buttons, adding cognitive load and reducing the clarity of the button's actual primary action.
**Action:** Always wrap decorative emojis within interactive elements like buttons and links in a `<span aria-hidden="true">` to hide them from assistive technologies while keeping them visible to sighted users.
