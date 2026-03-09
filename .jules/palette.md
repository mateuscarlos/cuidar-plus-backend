## 2024-05-15 - Accessible Emojis in Links
**Learning:** Screen readers announce raw emojis in UI elements (like buttons or links) literally (e.g., "Document facing up"), which clutters the experience when the text alongside it is already descriptive.
**Action:** Wrap decorative emojis in `<span aria-hidden="true">` and ensure the parent interactive element has a clear, descriptive `aria-label` or text content to provide context without redundancy.
