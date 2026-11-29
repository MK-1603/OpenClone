# OpenClone UI/UX Engineering Intelligence System (UEIS)
## The Canonical Specification for Professional Visual, Structural & Interaction Engineering

**Department:** UI/UX Engineering  
**Standard ID:** `SPEC-OPENCLONE-UEIS-2026`  
**Governing Standard:** OpenClone Design Intelligence & Experience Engineering (DIEE)  

---

## 1. Executive Summary & Purpose

Professional user interface engineering is not merely choosing colors, applying gradients, or placing cards on a canvas. True UI/UX engineering requires precise, deliberate, and mathematically governed decisions across both macro structure and micro detail:

- **Macro Engineering:** Product archetypes, user problem framing, mental models, information architecture, 1-screen-per-height floorplans, and resilient task recovery paths.
- **Micro Engineering:** Exact 1px borders, 22-step spatial scales, 6-state component contracts, 1px active button depression, harmonic oscillator springs, 48px touch targets, and 60/120 FPS compositor fluidity.

OpenClone provides an integrated, centralized **UI/UX Engineering Department** operating across **20 Specialized Domains**, **17 Agent Roles**, **22 Granular Spacing Steps**, **18 Typography Tokens**, and **3 Standardized Lifecycle Workflows**.

---

## 2. The 20 UI/UX Engineering Domains

```
+----------------------------------------------------------------------------------------------------+
|                             OPENCLONE UI/UX ENGINEERING DEPARTMENT                                 |
+----------------------------------------------------------------------------------------------------+
| 01. Design Strategy                 | Product archetypes, visual aesthetic vision, UX KPIs         |
| 02. UX Research                     | JTBD, persona discovery, real-world context constraints      |
| 03. Information Architecture        | Navigation hierarchies, sitemaps, content taxonomy           |
| 04. User Experience Architecture    | Page floorplans, progressive disclosure, viewport pacing     |
| 05. User Flow Engineering           | Task decision pathways, validation trees, recovery routes    |
| 06. Wireframe Engineering           | Low-fi structural zoning at 1440, 1024, and 390 viewports    |
| 07. Visual Interface Design         | Obsidian surfaces, top specular lights, authentic visuals    |
| 08. Design System Engineering       | 3-tier token hierarchy, dark/light theme switching, CSS vars |
| 09. Component Architecture          | Granular component specs, dimensional bounds, prop contracts |
| 10. Interaction Design              | 6-state matrix, 1px depression tactile press, hover lift     |
| 11. Responsive Engineering          | Multi-viewport adaptation, touch targets (>= 48px), no wrap  |
| 12. Typography Engineering          | Major Third modular scale, negative tracking, tabular-nums   |
| 13. Color Engineering               | HEX/RGB/HSL/OKLCH, 50-950 scale steps, WCAG 2.2 contrast     |
| 14. Layout Engineering              | CSS Grid, container queries, 22-step spacing, Z-index tiers  |
| 15. Accessibility Engineering       | WCAG 2.2 AA/AAA, screen reader tree, visible focus rings     |
| 16. Motion & Animation Engineering  | 60fps compositor springs, entrance choreography, no-motion   |
| 17. Design-to-Code Engineering      | High-fidelity translation to React/Vue/Svelte/HTML           |
| 18. Visual Quality Assurance        | Headless browser CDP testing, screenshot diffs, anti-slop    |
| 19. Usability Testing               | Cognitive walkthroughs, friction audits, task completion     |
| 20. Design Optimization             | Core Web Vitals (CLS < 0.05, INP < 150ms), CSS bundle purge   |
+----------------------------------------------------------------------------------------------------+
```

---

## 3. Granular Visual Engineering Matrix

### A. Color Engineering (HEX, RGB, HSL, OKLCH & Semantic Mapping)
Every color in an OpenClone project has an explicit purpose, mathematical definition, and contrast verification:

- **Perceptual Uniformity:** Full support for modern `oklch(lightness chroma hue)` color space to guarantee consistent perceptual lightness steps across hues.
- **Scale Steps:** 50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950.
- **Surface Elevation Hierarchy:**
  - `Canvas / Ground 0`: `#050506` (Deep Obsidian)
  - `Surface 1 (Sections)`: `#0A0A0C`
  - `Surface 2 (Bento Cards)`: `#111114`
  - `Surface 3 (Hover / Active)`: `#18181C`
  - `Surface Elevated (Modals / Drawers)`: `#202026`
- **Luxury Specular Highlight:** `box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.06)` applied to all elevated cards.
- **Contrast Ratios:** Minimum 4.5:1 for normal copy, 7:1 for high-contrast dark luxury text, 3:1 for interactive borders.

### B. Typography Engineering
- **Modular Scale:** Major Third (1.25 ratio).
- **Scale Tokens:**
  - `Display XL` (48px / 56px, bold, tracking -0.03em)
  - `Display LG` (40px / 48px, bold, tracking -0.025em)
  - `Display MD` (36px / 44px, bold, tracking -0.025em)
  - `Heading H1` (32px / 40px, semibold, tracking -0.02em)
  - `Heading H2` (24px / 32px, semibold, tracking -0.02em)
  - `Heading H3` (20px / 28px, semibold, tracking -0.015em)
  - `Heading H4` (18px / 26px, semibold, tracking -0.01em)
  - `Heading H5` (16px / 24px, semibold, tracking -0.005em)
  - `Heading H6` (14px / 20px, semibold, tracking 0.0em)
  - `Body XL` (18px / 28px, regular, tracking -0.005em)
  - `Body LG` (16px / 24px, regular, tracking 0.0em)
  - `Body MD` (14px / 20px, regular, tracking 0.0em)
  - `Body SM` (12px / 16px, regular, tracking +0.005em)
  - `Caption` (11px / 14px, medium, tracking +0.01em)
  - `Overline` (11px / 14px, semibold, uppercase, tracking +0.05em)
  - `Label` (13px / 18px, medium, tracking 0.0em)
  - `Helper Text` (12px / 16px, regular, tracking 0.0em)
  - `Code Text` (13px / 18px, monospace, `font-variant-numeric: tabular-nums`)
- **Anti-Slop Rule:** Headlines MUST use tight negative tracking (`-0.02em` to `-0.03em`) to eliminate loose, unstyled default text appearances.

### C. Spacing Scale (22 Granular Steps)
All padding, margin, gaps, and offsets MUST align to the canonical scale:
`0px`, `1px`, `2px`, `4px`, `6px`, `8px`, `10px`, `12px`, `14px`, `16px`, `20px`, `24px`, `28px`, `32px`, `40px`, `48px`, `56px`, `64px`, `72px`, `80px`, `96px`, `128px`.

### D. Component Dimensions & Bounding Boxes
- **Buttons:**
  - `sm`: Height 28px, Padding 4px 10px, Font 12px, Icon 14px, Radius 6px
  - `md`: Height 36px, Padding 6px 14px, Font 14px, Icon 16px, Radius 8px
  - `lg`: Height 44px, Padding 8px 18px, Font 16px, Icon 18px, Radius 8px
  - `xl`: Height 52px, Padding 12px 24px, Font 18px, Icon 20px, Radius 10px
- **Inputs:**
  - `sm`: Height 28px, Padding 4px 8px
  - `md`: Height 36px, Padding 6px 12px
  - `lg`: Height 44px, Padding 8px 16px
- **Navigation:** Sidebar 240px (expanded) / 64px (icon rail); Header 56px / 64px.
- **Container Max Widths:** Compact (448px), Standard (896px), Dashboard (1280px), Full Canvas (1536px).

### E. 6-State Component Matrix
Every interactive component implements all 6 operational states:
1. `DEFAULT (Resting)`: Crisp border, balanced typography, subtle elevation.
2. `HOVER`: 2px card lift (`translateY(-2px)`) or surface illumination.
3. `ACTIVE / PRESSED`: 1px downward depression (`translateY(1px) scale(0.985)`) with instant 90ms release.
4. `FOCUS-VISIBLE`: 2px high-contrast focus ring with 2px offset.
5. `DISABLED`: Opacity 0.45, `cursor: not-allowed`, pointer events none.
6. `LOADING / SKELETON`: Shimmering gradient mask on GPU compositor (`aria-busy="true"`).

### F. Motion & 60fps Compositor Invariants
- **Compositor Rule:** Animate **ONLY `transform` and `opacity`**. Never animate `width`, `height`, `margin`, `padding`, `top`, or `left`.
- **Harmonic Spring Oscillators:**
  - `Snappy`: Stiffness 400, Damping 30, Mass 0.8 (Buttons, Toggles, Badges).
  - `Smooth`: Stiffness 260, Damping 24, Mass 1.0 (Modals, Command Palettes).
  - `Gentle`: Stiffness 180, Damping 22, Mass 1.2 (Bento Grids, Accordions).
- **Reduced Motion:** Mandatory `@media (prefers-reduced-motion: reduce)` converting all springs to instant cuts without spatial translation.

---

## 4. Standardized UI/UX Engineering Workflows

### Workflow A: New Product Design (Greenfield)
```
Requirement Analysis (D01)
  ↓
UX Research & JTBD (D02)
  ↓
Information Architecture (D03)
  ↓
User Flows & Decision Trees (D05)
  ↓
Structural Wireframes (D06)
  ↓
Design System Setup (D08)
  ↓
High-Fidelity UI Design (D07)
  ↓
Design Review Gate (D18 -> GATE: READY)
  ↓
Component Implementation (D17)
  ↓
Visual & Accessibility QA (D15/D18 -> GATE: PASS)
```

### Workflow B: Existing Application Improvement (Brownfield)
```
Repository & Token Inspection (D01)
  ↓
Anti-AI-Slop & Contrast Audit (D18)
  ↓
Removal-First Plan (PRESERVE, MODIFY, REMOVE, ADD) (D04)
  ↓
Controlled Token Alignment (D08)
  ↓
Regression & Visual Finish (D18)
```

### Workflow C: Design-to-Code Engineering
```
Specification Ingestion (D07)
  ↓
Token & Prop Binding (D09)
  ↓
Interaction State Engineering (D10)
  ↓
Motion & Spring Integration (D16)
  ↓
Responsive & Accessibility Verification (D15)
```

---

## 5. Software Architecture & Module Map

All UI/UX Engineering capabilities are organized inside `src/openclone/uiux/`:

- [tokens.py](file:///d:/New%20folder/OpenClone/src/openclone/uiux/tokens.py): Mathematical ColorEngine (HEX/RGB/HSL/OKLCH), WCAG contrast calculator, Typography, Spacing, Dimension, and Elevation tokens.
- [domains.py](file:///d:/New%20folder/OpenClone/src/openclone/uiux/domains.py): The 20 UI/UX Engineering Domain definitions with inputs, outputs, skills, and dependencies.
- [components.py](file:///d:/New%20folder/OpenClone/src/openclone/uiux/components.py): Canonical catalog of Foundation, Navigation, Data, Feedback, Overlay, and Layout components with 6-state matrices.
- [workflows.py](file:///d:/New%20folder/OpenClone/src/openclone/uiux/workflows.py): Formal executable workflows (A: New Product, B: Existing App, C: Design-to-Code).
- [quality.py](file:///d:/New%20folder/OpenClone/src/openclone/uiux/quality.py): UI/UX Quality Evaluator scanning for AI slop, contrast violations, compositor errors, and arbitrary spacing.
- [registry.py](file:///d:/New%20folder/OpenClone/src/openclone/uiux/registry.py): Centralized registry coordinating domains, 17 specialist agent roles, components, and workflows.
- [__init__.py](file:///d:/New%20folder/OpenClone/src/openclone/uiux/__init__.py): Clean root interface for the OpenClone framework.
