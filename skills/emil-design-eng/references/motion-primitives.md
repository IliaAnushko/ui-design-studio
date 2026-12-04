# Motion Primitives Reference (`https://motion-primitives.com`)

Official React + `motion/react` + Tailwind CSS copy-paste component registry (`ibelick/motion-primitives`), pre-calibrated for `ui-design-studio` CSS tokens and Emil Kowalski motion physics.

---

## Local Pre-Skinned Templates (Offline-First)

Ready-to-use `.tsx` files live inside `../templates/` with zero hardcoded `bg-white` / `zinc-*` grays, React 19 strict TypeScript types, `tactile-press` feedback, and `<MotionConfig reducedMotion="user">` safety:

| Template Name | File (`../templates/`) | Dependencies | Hooks Auto-Added |
| :--- | :--- | :--- | :--- |
| `animated-background` | `animated-background.tsx` | `motion`, `clsx`, `tailwind-merge` | — |
| `transition-panel` | `transition-panel.tsx` | `motion`, `clsx`, `tailwind-merge` | — |
| `sliding-number` | `sliding-number.tsx` | `motion`, `clsx`, `tailwind-merge`, `react-use-measure` | — |
| `text-morph` | `text-morph.tsx` | `motion`, `clsx`, `tailwind-merge` | — |
| `morphing-popover` | `morphing-popover.tsx` | `motion`, `clsx`, `tailwind-merge` | `hooks/useClickOutside.tsx` |
| `morphing-dialog` | `morphing-dialog.tsx` | `motion`, `clsx`, `tailwind-merge` | `hooks/useClickOutside.tsx` |
| `disclosure` | `disclosure.tsx` | `motion`, `clsx`, `tailwind-merge` | — |
| `toolbar-expandable` | `toolbar-expandable.tsx` | `motion`, `clsx`, `tailwind-merge`, `react-use-measure` | `hooks/useClickOutside.tsx` |
| `tilt` | `tilt.tsx` | `motion` | — |
| `sound-toggle` | `sound-toggle.tsx` | `clsx`, `tailwind-merge` | `hooks/useSoundEffect.ts` |

### Instant Installation via Bundled Script (Works Offline in Sandbox)

```powershell
# List all bundled templates and dependencies
python "$env:USERPROFILE\.gemini\config\plugins\ui-design-studio\skills\emil-design-eng\scripts\add_template.py" --list

# Install specific primitives + required hooks + src/lib/utils.ts into a React project
python "$env:USERPROFILE\.gemini\config\plugins\ui-design-studio\skills\emil-design-eng\scripts\add_template.py" --project "<project-root>" animated-background transition-panel sliding-number text-morph

# Install all bundled templates (pass --alias "@/" if your project prefers tsconfig path aliases)
python "$env:USERPROFILE\.gemini\config\plugins\ui-design-studio\skills\emil-design-eng\scripts\add_template.py" --project "<project-root>" --all
```

Ensure target `package.json` includes required runtime packages (`npm install motion clsx tailwind-merge`, plus `react-use-measure` when using `sliding-number` or `toolbar-expandable`).

### Mandatory Project Integration Rules

1. **Import `tokens.css` variables** (`--color-surface-1`, `--color-surface-glass`, `--color-border`, `--color-border-strong`, `--color-foreground`, `--color-accent-soft`, `--color-accent-border`, `--shadow-panel`, `--radius-*`) and define `.tactile-press:active { transform: scale(0.97); }`.
2. **Wrap root app in `<MotionConfig reducedMotion="user">`** so all animations automatically respect `prefers-reduced-motion`.
3. **Never install `glow-effect` or `cursor`** from the upstream registry — both trigger `AI Tells` violations (`NO Neon/Outer Glows`, `NO Custom Mouse Cursors`).

---

## Remote Registry Catalog (`registry.json` Fallback)

If a project specifically needs an extra Motion Primitives widget beyond the 9 pre-skinned local templates (for example `dock`, `image-comparison`, `carousel`, `scroll-progress`, `infinite-slider`, `magnetic`, `spotlight`, or `border-trail`), install from upstream and immediately re-skin hardcoded Tailwind classes to `tokens.css` variables:

```powershell
npx motion-primitives@latest add <component-name>
# or
npx shadcn@latest add @motion-primitives/<component-name>
```

| Category | Registry Name | Purpose & Widget Fit | Extra Deps / Files |
| :--- | :--- | :--- | :--- |
| **Tabs / Segmented Controls** | `animated-background` | Smooth `layoutId` pill/highlight gliding between active buttons or hover rows | Local template ready |
| **State / View Switching** | `transition-panel` | `AnimatePresence mode="popLayout"` multi-step wizards, tab panels, recipe cards | Local template ready |
| **Numbers / Metrics** | `sliding-number` | Tabular vertical digit roll for calculators, counters, timers, telemetry | Local template ready |
| **Dynamic Text** | `text-morph`, `text-roll`, `text-effect`, `text-shimmer`, `text-scramble` | Morphing labels on state toggles (`Copy` -> `Copied`), subtle headline reveals | `text-morph` ready locally |
| **Overlays & Expansion** | `morphing-popover`, `morphing-dialog`, `dialog`, `disclosure`, `accordion` | Trigger-anchored expanding popovers/panels and height-animated disclosures | `morphing-popover`, `morphing-dialog`, `disclosure` ready locally |
| **Toolbars & Navigation** | `toolbar-dynamic`, `toolbar-expandable`, `dock` | Interactive floating action bars, expandable filter toolbars, dock magnification | `toolbar-expandable` ready locally |
| **Spatial & Media** | `tilt`, `spotlight`, `magnetic`, `image-comparison`, `carousel`, `progressive-blur` | 3D cursor-tilting showcase pedestals, drag comparison sliders | `tilt` ready locally |
| **Scroll & Layout** | `in-view`, `animated-group`, `scroll-progress`, `infinite-slider`, `border-trail` | Viewport staggers, scroll progress indicators, marquee strips | Upstream CLI |
