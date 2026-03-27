## 2024-03-27 - Hide decorative emojis from screen readers
**Learning:** Screen readers announce emojis literally, which can be noisy or confusing for decorative elements (e.g. "document emoji API Documentation"). Wrapping these in `<span aria-hidden="true">` stops this, significantly improving the experience for screen reader users and reducing cognitive load.
**Action:** Always wrap non-functional, decorative emojis and icons in an `aria-hidden` container to ensure text is read clearly and without interruption.
