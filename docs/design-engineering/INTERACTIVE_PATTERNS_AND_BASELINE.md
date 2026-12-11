# Interactive Patterns & Modern Platform Baseline Guide

**Version:** `2.3.0`  
**Baseline Verification Date:** 2026-12-07 (verified via MDN / web.dev / caniuse Baseline data; never relies on unverified memory).

---

## Part I — Twelve Production Interactive Patterns (Phase 2)

Every pattern below includes: **Code Example**, **Accessibility Contract**, **Reduced-Motion Fallback**, and **Anti-Slop Justification**.

### 1. Command Palette (`⌘K` / `Ctrl+K`)
- **Code Example:**
```html
<button type="button" class="kbd-trigger" aria-haspopup="dialog" aria-controls="cmd-dialog">
  Search <kbd>⌘K</kbd>
</button>
<dialog id="cmd-dialog" aria-label="Command palette">
  <input type="search" role="combobox" aria-expanded="true" aria-controls="cmd-list" placeholder="Jump to page or action…" />
  <ul id="cmd-list" role="listbox"><li role="option" aria-selected="true">Dashboard</li></ul>
</dialog>
```
- **A11y Contract:** Native `<dialog>.showModal()` traps focus, restores focus to trigger on `Esc`, and binds `aria-activedescendant` for arrow-key selection.
- **Reduced-Motion Fallback:** `@media (prefers-reduced-motion: reduce) { dialog[open] { animation: none; } }`
- **Anti-Slop Justification:** Replaces decorative search bars with real keyboard-first navigation.

### 2. Live Product Surfaces (Interactive Preview & State Switcher)
- **Code Example:**
```html
<div class="live-surface" role="region" aria-label="Interactive schedule preview">
  <div role="tablist" aria-label="View mode">
    <button role="tab" aria-selected="true" data-view="grid">Grid</button>
    <button role="tab" aria-selected="false" data-view="list">List</button>
  </div>
  <div role="tabpanel" aria-live="polite" data-state="ready"></div>
</div>
```
- **A11y Contract:** Full `tablist`/`tab`/`tabpanel` ARIA roles with ArrowLeft/Right keyboard roving `tabindex`.
- **Reduced-Motion Fallback:** Instant panel swap (`transition: none`).
- **Anti-Slop Justification:** Proves real product utility above the fold instead of static mockup images or filler pills.

### 3. Optimistic UI with Rollback
- **Code Example:**
```js
async function toggleSave(btn, apiCall) {
  const prev = btn.getAttribute("aria-pressed") === "true";
  btn.setAttribute("aria-pressed", String(!prev));
  try { await apiCall(!prev); announce("Saved."); }
  catch { btn.setAttribute("aria-pressed", String(prev)); announce("Save failed. Reverted.", "assertive"); }
}
```
- **A11y Contract:** Toggle uses `aria-pressed`; failure reverts state and notifies via `aria-live="assertive"`.
- **Reduced-Motion Fallback:** State badge updates without pulse/bounce keyframes.
- **Anti-Slop Justification:** Eliminates blocking full-screen spinners for deterministic user mutations.

### 4. Drag & Reorder with WCAG 2.2 SC 2.5.7 Non-Drag Alternative
- **Code Example:**
```html
<li draggable="true" data-item="1">
  <span>Module 1</span>
  <div class="reorder-controls">
    <button type="button" aria-label="Move Module 1 up" onclick="moveItem(1, -1)">↑</button>
    <button type="button" aria-label="Move Module 1 down" onclick="moveItem(1, 1)">↓</button>
  </div>
</li>
```
- **A11y Contract:** Single-pointer click controls (`>=44x44px`, WCAG 2.2 SC 2.5.7 & 2.5.8) paired with `aria-live="polite"` announcing new position.
- **Reduced-Motion Fallback:** Instant DOM reorder without FLIP translation.
- **Anti-Slop Justification:** Guarantees motor-accessibility without sacrificing desktop drag ergonomics.

### 5. Touch Gestures & Thumb-Zone Ergonomics
- **Code Example:**
```css
.mobile-action-bar {
  position: sticky; bottom: 0; padding-inline: var(--gutter);
  padding-bottom: max(12px, env(safe-area-inset-bottom));
}
.mobile-action-bar button { min-width: 44px; min-height: 44px; }
```
- **A11y Contract:** Every primary action reachable without swipe-only gating; `>=44x44px` target size + `>=8px` gap.
- **Reduced-Motion Fallback:** Sheet opens immediately (`transform: translateY(0)` without spring overshoot).
- **Anti-Slop Justification:** Prevents unreachable top-corner buttons on mobile viewports.

### 6. Scroll-Driven Animations with `IntersectionObserver` Fallback
- **Code Example:**
```css
.reveal-card { opacity: 0; transform: translateY(16px); }
.reveal-card.is-visible { opacity: 1; transform: none; transition: opacity 280ms var(--ease-spring), transform 280ms var(--ease-spring); }
@supports (animation-timeline: view()) {
  .scroll-parallax { animation: subtle-rise linear both; animation-timeline: view(); animation-range: entry 0% cover 30%; }
}
```
- **A11y Contract:** Never hide critical content permanently behind failed scroll triggers; `IntersectionObserver` reveals on intersect, and `prefers-reduced-motion: reduce` sets `opacity: 1; transform: none; animation: none`.
- **Anti-Slop Justification:** Compositor-only `transform`/`opacity` reveals replace heavy JS scroll-jacking.

### 7. View Transitions API
- **Code Example:**
```js
function navigateView(updateDom) {
  if (!document.startViewTransition || matchMedia("(prefers-reduced-motion: reduce)").matches) {
    return updateDom();
  }
  document.startViewTransition(updateDom);
}
```
```css
.hero-card { view-transition-name: active-card; }
@media (prefers-reduced-motion: reduce) { ::view-transition-group(*) { animation: none !important; } }
```
- **A11y Contract:** Focus moves explicitly to the new view's `<h1>` or main region after transition resolves.
- **Anti-Slop Justification:** Native spatial continuity without heavy routing animation wrappers.

### 8. Native `linear()` Springs & Framer Motion
- **Code Example:**
```css
:root { --ease-linear-spring: linear(0, 0.009, 0.035 2.1%, 0.141 4.4%, 0.723 12.9%, 0.938 18.2%, 1.017 22.8%, 1.005 33%, 1); }
```
```tsx
<MotionConfig reducedMotion="user">
  <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ type: "spring", stiffness: 320, damping: 28 }} />
</MotionConfig>
```
- **A11y Contract:** `<MotionConfig reducedMotion="user">` respects OS motion preferences automatically.
- **Anti-Slop Justification:** Crisp physical settling without bouncy cartoon overshoot.

### 9. 3D Interactive Components with Performance Budgets
- **Budget Contract:** Use CSS 3D (`perspective: 1000px`, `<=4deg` tilt) for cards/diagrams; reserve Three.js/R3F for genuine spatial scenes (`<=50k` triangles mobile, `<=1024px` compressed textures, `<=60fps`, `IntersectionObserver` pause offscreen).
- **Reduced-Motion Fallback:** Static 2D front-face render; disable `rotateX`/`rotateY` and continuous orbits.
- **Anti-Slop Justification:** No gratuitous spinning 3D blobs when a crisp SVG/CSS surface communicates faster.

### 10. Skeletons, Progressive SVG Checkmark & Stagger (`<350ms`)
- **Code Example:**
```css
.stagger-item { animation: enter 240ms var(--ease-spring) both; animation-delay: min(calc(var(--i, 0) * 45ms), 270ms); }
.check-path { stroke-dasharray: 24; stroke-dashoffset: 24; transition: stroke-dashoffset 280ms var(--ease-spring); }
.is-complete .check-path { stroke-dashoffset: 0; }
@media (prefers-reduced-motion: reduce) { .stagger-item { animation: none; } .check-path { stroke-dashoffset: 0; transition: none; } }
```
- **A11y Contract:** Skeleton containers carry `aria-busy="true"` and reserve exact final height (`CLS < 0.05`).
- **Anti-Slop Justification:** Total stagger capped under `350ms` so users never wait on decorative entrances.

### 11. Theme & Morphism Personalization Without Flash (FOUC-Free)
- **Code Example:**
```html
<script>
  (() => {
    const t = localStorage.getItem("oc-theme") || (matchMedia("(prefers-color-scheme: light)").matches ? "editorial-light" : "obsidian");
    document.documentElement.setAttribute("data-theme", t);
  })();
</script>
```
- **A11y Contract:** Every `[data-theme]` and `[data-morphism]` (`glass`, `neu`, `brutal`, `swiss`, `obsidian`) preserves `>=4.5:1` text contrast and `>=3:1` UI border contrast.
- **Reduced-Motion Fallback:** Instant theme variable swap without slow background color fades.
- **Anti-Slop Justification:** Empowers user choice while preventing white-flash eye strain on load.

### 12. `aria-live` Toast & Status Notifications
- **Code Example:**
```html
<div id="toast-region" role="status" aria-live="polite" aria-atomic="true"></div>
```
- **A11y Contract:** Non-blocking toasts never steal focus; critical errors use `role="alert"` (`aria-live="assertive"`) and remain dismissible via keyboard.
- **Reduced-Motion Fallback:** Opacity fade-free appearance.
- **Anti-Slop Justification:** Replaces intrusive modal alerts for routine feedback.

---

## Part II — Modern CSS & Web Platform Baseline Matrix (Phase 3)

| Feature | 2026 Baseline Status | Guard / Adoption Rule |
|---|---|---|
| `@layer`, CSS Nesting, `:has()`, `subgrid`, `@container` | **Baseline Widely/Newly Available** | Adopt directly; use `@layer reset, tokens, base, components, utilities;` to prevent specificity wars. |
| `oklch()`, `color-mix()`, `light-dark()` | **Baseline** | Use `oklch()` / `color-mix()` for perceptual scales; set `color-scheme: light dark` for `light-dark()`. |
| Logical Properties (`margin-inline`, `padding-inline`, `inset-inline`) | **Baseline Widely Available** | Mandatory for RTL/i18n readiness instead of `margin-left`/`padding-right`. |
| `[popover]`, `<dialog>`, `@starting-style` | **Baseline Newly Available** | Prefer native top-layer `[popover]` and `<dialog>` over custom z-index portal hacks; guard `@starting-style` cleanly. |
| CSS Anchor Positioning (`position-anchor`, `anchor()`) | **Baseline Newly Available (early 2026)** | Chrome/Edge 125+, Safari 26+, Firefox 147+. Guard with `@supports (anchor-name: --a)` when supporting older ESRs. |
| `field-sizing: content` | **Baseline Newly Available (June 2026)** | Chrome/Edge 123+, Safari 26.2+, Firefox 152+. Progressive enhancement for auto-growing `<textarea>`. |
| `scroll()` / `view()` Scroll-Driven Animations | **Baseline Newly Available (Oct 2026)** | Chrome 115+, Safari, Firefox 159+. Always wrap in `@supports (animation-timeline: view())` + `prefers-reduced-motion` guard. |
| View Transitions API (`document.startViewTransition`, `view-transition-name`) | **Baseline Newly Available (same-doc)** | Feature-detect `document.startViewTransition` in JS; wrap MPA `@view-transition` with `@supports`. |
| `interpolate-size: allow-keywords` | **Limited Availability / Not Baseline** | Chromium 129+ only; pending Firefox & Safari. MUST guard with `@supports (interpolate-size: allow-keywords)` and keep `grid-template-rows: 0fr -> 1fr` fallback. |
| `text-wrap: balance` / `pretty`, `scroll-snap`, `content-visibility: auto`, `100dvh/svh/lvh` | **Baseline** | Use `text-wrap: balance` on headings, `100dvh` with `100vh` fallback if needed, `content-visibility: auto` on below-fold heavy lists. |

### Outdated Patterns Flagged & Fixed in Repo
1. `src/openclone/uiux/tokens.py` previously had `"--ui-overflow-x": "hidden"` (breaks `position: sticky`). Updated in Phase 0 to `"clip"`.
2. Skills previously hardcoded `calc(100dvh - 60px)` instead of `var(--nav-h)`. Standardized to `var(--nav-h)` and `var(--gutter)`.
