---
version: alpha
name: Midnight — felippeximenes profile
description: A Linear-inspired near-black system for this GitHub profile. Charcoal panels with hairline borders, white-to-grey gradient display type, and the FX orange as the only chromatic accent (logo + hero glow). Adapted from the Linear DESIGN.md in VoltAgent/awesome-design-md.

colors:
  canvas: "#08090a"
  panel: "#0f1011"
  panel-2: "#141516"
  ink: "#f7f8f8"
  ink-muted: "#d0d6e0"
  ink-subtle: "#8a8f98"
  ink-tertiary: "#62666d"
  hairline: "#23252a"
  hairline-strong: "#34343a"
  accent: "#ff5a1f"   # FX orange — logo and hero glow only
  live: "#27a644"     # status dot only

typography:
  display: { fontFamily: Inter, fontSize: 58px, fontWeight: 600, letterSpacing: -2.2px, fill: "gradient ink → ink-subtle" }
  card-title: { fontFamily: Inter, fontSize: 24px, fontWeight: 600, letterSpacing: -0.6px }
  body: { fontFamily: Inter, fontSize: 14–17px, fontWeight: 400 }
  pill: { fontFamily: Inter, fontSize: 13px, fontWeight: 500 }
  mono-label: { fontFamily: Geist Mono, fontSize: 10.5–12px, fontWeight: 400, letterSpacing: 0.6–1.2px, uppercase }

rounded: { chip: 6px, card: 14px, hero: 16px, pill: 9999px }
---

## Visual theme
Quiet, technical, slightly luxurious. Depth comes from surface steps (canvas → panel → panel-2) and 1px hairlines, never from drop shadows. A faint white "edge light" gradient sits on the top border of each panel.

## Rules
- One accent. Orange appears in the logo and the hero glow; nothing else is orange.
- Grey does the hierarchy: ink for titles, ink-subtle for body, ink-tertiary for metadata.
- Mono uppercase is for labels, tags and stack lines only.
- Motion is limited to the pulsing status dot.
- Every SVG is self-contained (subset WOFF2 fonts + inline logo) because GitHub's image proxy blocks external requests.

## Components
- **Hero** (`assets/hero.svg`, live): logo, status pill, gradient headline, subline, 3 stats.
- **Project card** (`assets/cards/*.svg`): wide (592) or narrow (352) + 8px transparent gutter on the inner side so pairs sit flush at 62.5% / 37.5%.
- **Toolbox** (`assets/stack.svg`): 4 columns with hairline dividers, spoken languages row.
- **Section label** (`assets/labels/*.svg`): transparent, mid-grey; readable in GitHub light and dark.
- **Link pill** (`assets/links/*.svg`).

## Editing
Copy, projects, stack and links: `design/content.py`. Tokens and components: `design/midnight.py`. Rebuild with `python build_static.py && python main.py --demo`.
