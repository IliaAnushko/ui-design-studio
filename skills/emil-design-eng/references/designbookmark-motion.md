# DesignBookmark Motion Reference (`https://designbookmark.com/motion`)

Offline-indexed catalog of 97 animated UI micro-widgets (`74` free, `23` Pro) plus public snippet extractor (`scripts/designbookmark_motion.py`).

## Mandatory Workflow

1. **Ask Before Stage 3:** Before building widgets, confirm with the user if they want you to search `designbookmark.com/motion` for fitting animations (`AGENTS.md` Stage 3 Gate).
2. **Search Locally First (Works Offline Inside Sandbox):**
   ```powershell
   # Search by keyword (prioritizes FREE widgets with dedicated detail pages)
   python "$env:USERPROFILE\.gemini\config\plugins\ui-design-studio\skills\emil-design-eng\scripts\designbookmark_motion.py" search "copy button" --free-only

   # Browse by category: Buttons | Inputs | Navigation | Cards | AI | Text
   python "$env:USERPROFILE\.gemini\config\plugins\ui-design-studio\skills\emil-design-eng\scripts\designbookmark_motion.py" list --category Inputs --free-only
   ```
3. **Fetch Public Widget Implementation (Free Detail Pages Only):**
   ```powershell
   python "$env:USERPROFILE\.gemini\config\plugins\ui-design-studio\skills\emil-design-eng\scripts\designbookmark_motion.py" fetch copy-button
   ```
   - Never attempt to bypass `PRO` paywalls (`tier: "pro"` items are inspiration/concept only).
   - Items without dedicated `/motion/<slug>` pages (`has_detail_page: false`) expose concept references via `/motion#<slug>`.

## Mandatory Porting Rules (`AGENTS.md` Compliance)

1. **Never paste raw HTML/colors verbatim:** Translate extracted animation mechanics and spring physics into the project stack (`React + motion/react + Tailwind CSS`, or CSS transitions/WAAPI for pure HTML).
2. **Re-skin completely to `tokens.css` / `MASTER.md`:** Replace any extracted theme colors, borders, or typography with the calibrated design system variables (`--color-surface-*`, `--color-accent`, `--ease-out`, Cyrillic fonts).
3. **Apply Emil & Anti-Slop Guards:** Remove any `scale(0)` / `ease-in`, add `:active { transform: scale(0.97); }`, isolate hover effects inside `@media (hover: hover) and (pointer: fine)`, wrap in `<MotionConfig reducedMotion="user">`, and remove any widget eyebrow/banner labels (`LIVE DEMO`, etc.).
