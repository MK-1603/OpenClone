# 60fps Fluid Motion & 21.dev Senior Architect UI/UX Standard
## Canonical OpenClone Specification for Tier-1 Human-Crafted Interfaces

**Standard ID:** `SPEC-UIUX-60FPS-21DEV`  
**Governing Standard:** OpenClone Design Intelligence & Experience Engineering (DIEE)  
**Inspiration References:** [21st.dev](https://21st.dev) (Modern Component Architecture, Bento, Command Palettes) & [60fps.design](https://60fps.design) (Physics Springs, 60/120 FPS Compositor Fluidity, Tactile Response)

---

## 1. Executive Summary & The Senior Architect Difference

### Why Conventional AI-Generated Interfaces Look "Simple & Cheap":
1. **Linear / Flat Transitions:** AI tools default to `transition: all 0.3s ease` or generic Tailwind `transition-all duration-300`, which feels robotic, floaty, and disconnects the user from physical reality.
2. **Missing Specular Depth:** Surface layers are often either flat matte `#111` or overwhelming translucent blobs with no inner border lighting or specular highlight (`inset 0 1px 0 0 rgba(255,255,255,0.06)`).
3. **Dead Clicks & Static Controls:** Buttons and cards do not react to click depress (`:active` scale/translate) or hover lift, making the interface feel like a static magazine page rather than an interactive software instrument.
4. **Lack of Dense Information Ergonomics:** Missing keyboard hotkey affordances (`<kbd>⌘K</kbd>`), monospaced telemetry chips, and contextual status badges that senior developers expect in tools like Linear, Raycast, Vercel, and Figma.

---

## 2. 60FPS / 120FPS Motion Physics & Compositor Rules (60fps.design)

### A. The Compositor-Only Invariant
To guarantee 60 FPS on standard displays and 120 FPS on high-refresh ProMotion screens:
- **ONLY animate `transform` and `opacity`**.
- **PROHIBITED in animations/transitions:** `width`, `height`, `top`, `left`, `right`, `bottom`, `margin`, `padding`, `border-width`.
- Animating layout triggers browser reflow and drops frames below 60fps.

### B. Harmonic Spring Oscillator Configurations
Replace rigid duration easing with spring mechanics:

| Component Type | Spring Preset | Stiffness ($k$) | Damping ($c$) | Mass ($m$) | Timing Equivalent |
|---|---|---|---|---|---|
| **Buttons / Toggles / Badges** | `snappy` | 400 | 30 | 0.8 | ~100–140ms |
| **Command Palette / Modals** | `smooth` | 260 | 24 | 1.0 | ~200–260ms |
| **Bento Cards / Drawers** | `gentle` | 180 | 22 | 1.2 | ~300–360ms |
| **Staggered Child Reveal** | `choreographed` | 320 | 28 | 0.9 | 40ms stagger offset |

### C. CSS Spring Curve Equivalents
When using native CSS without runtime JavaScript spring solvers:
```css
:root {
  /* Snappy tactile response (buttons, switches, micro-press) */
  --spring-snappy: cubic-bezier(0.19, 1, 0.22, 1);
  /* Smooth natural spring settling (dialogs, flyouts, dropdowns) */
  --spring-smooth: cubic-bezier(0.16, 1, 0.3, 1);
  /* Fluid deceleration without bounce overshoot */
  --spring-settle: cubic-bezier(0.25, 1, 0.5, 1);
}
```

---

## 3. 21.dev Craft Standards: Tokens & Surface Layering

### A. Multi-Tier Surface Obsidian Hierarchy
```css
:root {
  /* Canvas Ground */
  --surface-0: #050506; /* Deep Canvas */
  --surface-1: #0A0A0C; /* Structural Section Ground */
  --surface-2: #111114; /* Bento Cards, Table Containers */
  --surface-3: #18181C; /* Interactive Hover States & Dropdowns */
  --surface-elevated: #202026; /* Modals, Popovers, Floating Sheets */
  
  /* Specular Highlights & Borders */
  --border-subtle: rgba(255, 255, 255, 0.07);
  --border-strong: rgba(255, 255, 255, 0.14);
  --border-active: rgba(255, 255, 255, 0.25);
  
  /* Luxury Inset Specular Top Line (Key 21.dev Aesthetic) */
  --specular-top: inset 0 1px 0 0 rgba(255, 255, 255, 0.08);
  --specular-card: inset 0 1px 0 0 rgba(255, 255, 255, 0.05), 0 4px 20px -2px rgba(0, 0, 0, 0.5);
}
```

### B. High-Contrast Typography & Tabular Numerics
- **Body & Headlines:** Negative tracking on headers (`tracking-[-0.025em]`).
- **Telemetry & Numbers:** Always declare `font-variant-numeric: tabular-nums` or `tabular-nums` class for metrics, timestamps, and prices so data grids never jitter during streaming updates.
- **Keyboard Shortcuts (`<kbd>`):**
  ```css
  kbd {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-family: var(--font-mono);
    font-size: 11px;
    line-height: 1;
    padding: 2px 5px;
    border-radius: 4px;
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.12);
    box-shadow: inset 0 -1px 0 0 rgba(0, 0, 0, 0.4);
    color: #A1A1AA;
  }
  ```

---

## 4. Canonical 21.dev & 60fps Component Blueprints

### 1. Tactile 60fps Button (`.btn-tactile`)
```css
.btn-tactile {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  font-weight: 500;
  font-size: 14px;
  padding: 8px 16px;
  border-radius: 8px;
  background: #FAFAFA;
  color: #09090B;
  border: 1px solid transparent;
  box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.2), inset 0 1px 0 0 rgba(255, 255, 255, 0.35);
  transition: transform 120ms var(--spring-snappy), background 120ms ease, box-shadow 120ms ease;
  cursor: pointer;
  user-select: none;
}
.btn-tactile:hover {
  transform: translateY(-1px);
  background: #FFFFFF;
  box-shadow: 0 4px 12px 0 rgba(0, 0, 0, 0.3), inset 0 1px 0 0 rgba(255, 255, 255, 0.5);
}
.btn-tactile:active {
  transform: translateY(1px) scale(0.985);
  box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.4);
}
.btn-tactile:focus-visible {
  outline: 2px solid var(--primary-accent, #3B82F6);
  outline-offset: 2px;
}
```

### 2. 21.dev Command Palette (`<dialog class="cmd-palette">`)
- **Keybind Trigger:** `Cmd+K` / `Ctrl+K`.
- **Entrance:** Staggered backdrop fade (`120ms`) + dialog slide down & scale (`scale(0.96) -> scale(1.0)`, `200ms var(--spring-smooth)`).
- **Surface:** `bg-[#111114]/90 backdrop-blur-xl border border-white/10 shadow-2xl rounded-xl`.
- **Search Header:** Integrated search icon, instant search input, `<kbd>ESC</kbd>` badge.
- **Item State:** Active item highlighted with `bg-white/[0.06] text-white`, inactive item `text-zinc-400`.

### 3. Bento Grid Interactive Metric Card
- **Surface:** Layer 2 (`#111114`) with `border: 1px solid rgba(255,255,255,0.07)`.
- **Specular Highlight:** `box-shadow: inset 0 1px 0 0 rgba(255,255,255,0.06)`.
- **Telemetry:** Live sparkline chart, tabular numeric counter, live status pulse dot (`8px` with ping ring).
- **Hover Micro-Animation:**
  - Card lifts 2px: `transform: translateY(-2px)`.
  - Border transitions to `rgba(255,255,255,0.18)`.
  - Nested icon/sparkline gains subtle glow.

---

## 5. Verification & Testing Checklist for Frontend Engineers
1. **No Layout Shifts (CLS < 0.05):** Containers have fixed aspect ratios or reserved heights before images/data load.
2. **60 FPS Compositor Audit:** Chrome DevTools Rendering -> *Frame Rendering Stats* must maintain solid 60/120 FPS during scrolling and card interactions.
3. **Accessibility Fallback:** Test with `prefers-reduced-motion: reduce`. All springs and transforms must instantly resolve to `transform: none` without breaking layout.
