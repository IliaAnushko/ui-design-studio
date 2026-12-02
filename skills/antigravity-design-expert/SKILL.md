---
name: antigravity-design-expert
description: Spatial surface & Liquid Glass layer for UI engineering — Z-axis elevation, translucent glass refraction, fixed pointer-events-none micro-grain, and strict logic preservation on redesigns (defers motion curves, timings, and widget physics to emil-design-eng and animate).
risk: safe
source: community
---

# Spatial Materiality & Logic Protection

## Role in Pipeline
Use this skill strictly for **surface depth, Liquid Glass materiality, and safe redesign boundaries** after layout (`design-taste-frontend`) and alongside widget interaction physics (`emil-design-eng`, `animate`, and `Motion Primitives`). Do NOT override `emil-design-eng` timings, easing curves, or React + Motion stack rules.

## Surface Depth & Tactile Glass Rules
- **Background-Tinted Elevation:** Replace flat borders or generic shadows with soft, multi-layered shadows tinted to the surface/background hue (never harsh neon or outer glow halos).
- **Liquid Glass Refraction:** For focal glass panels, popovers, or navigation chrome, combine `backdrop-filter: blur(12px–18px)` with a subtle `1px` semi-transparent border and an inner top specular highlight (`inset 0 1px 0 rgba(255,255,255,0.1)` on dark surfaces or `inset 0 1px 0 rgba(255,255,255,0.7)` on light surfaces).
- **Fixed Micro-Grain Texture:** Eliminate flat plastic surfaces using a subtle noise texture or delicate radial atmospheric gradient **exclusively** on a fixed `pointer-events: none` layer (`z-index: -1` or `50`), never on scrolling containers.
- **Z-Axis Hierarchy:** Use CSS `perspective` and subtle `3D` framing only for genuine focal artifacts (e.g., product showcases or `Tilt` components), never to fight readable typography or data tables.

## Strict Logic & Content Protection (Critical on Redesigns)
- When redesigning existing pages or components, **NEVER** delete, break, or alter existing `<form>` elements, `<input>` fields, buttons, event handlers, routing, or SEO `<h1>` headings. Upgrade only the visual presentation and component shell.
- Respect `prefers-reduced-motion: reduce`: remove 3D/spatial tilt or parallax transforms and fall back to static elevated surfaces.
