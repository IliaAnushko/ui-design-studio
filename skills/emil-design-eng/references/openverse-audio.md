# Openverse UI Audio Reference (`https://api.openverse.org`)

Anonymous open-licensed audio lookup and local downloader for tactile UI micro-sounds (`scripts/openverse_audio.py`).

## Mandatory Workflow

1. **Ask Before Stage 3:** Before adding any sound effects, always confirm with the user whether they want UI audio enabled on this project (`AGENTS.md` Stage 3 Gate).
2. **Search Short UI Sounds:** Query `https://api.openverse.org/v1/audio/` without an API key via `openverse_audio.py` (Note: Freesound UI SFX often have `"category": null`, so search by `q`, `length=shortest`, `license=cc0,pdm,by`, and strict `duration_ms` cap rather than `category=sound_effect`):
   ```powershell
   python "$env:USERPROFILE\.gemini\config\plugins\ui-design-studio\skills\emil-design-eng\scripts\openverse_audio.py" search "ui click" --max-ms 2500 --license cc0,pdm,by --limit 6
   ```
3. **Download Locally into `public/audio/` (Never Hotlink External CDNs):**
   ```powershell
   python "$env:USERPROFILE\.gemini\config\plugins\ui-design-studio\skills\emil-design-eng\scripts\openverse_audio.py" download "<uuid-or-url>" --out "<project-root>\public\audio\click.mp3" --credits "<project-root>\CREDITS.md"
   ```
   - Prefer `cc0` or `pdm` licenses when available.
   - If using `by` / `by-sa`, keep the attribution written to `CREDITS.md` or cite the author cleanly in the project footer/about drawer.
4. **Install `SoundToggle` + `useSoundEffect` Hook:**
   ```powershell
   python "$env:USERPROFILE\.gemini\config\plugins\ui-design-studio\skills\emil-design-eng\scripts\add_template.py" --project "<project-root>" sound-toggle
   ```

## Audio Craft & Restraint Rules

- **Sound Only High-Signal Actions:** Play subtle sounds (`volume: 0.15–0.28`) only on deliberate triggers (button confirm, switch toggle, copy success, craft/submit outcome) — **never** on mouse hover, continuous scroll, or every keystroke.
- **Always Ship a Mute Switch:** Include `SoundToggle` (or equivalent visible button wired to `useSoundSetting()`) in the UI header or controls so the user can mute/unmute at any time.
- **Accessibility & Autoplay Safety:** `useSoundEffect` defaults muted if `prefers-reduced-motion: reduce` (until explicitly toggled on) and catches browser autoplay blocks silently.
