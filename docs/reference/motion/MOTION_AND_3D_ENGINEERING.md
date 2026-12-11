# OpenClone — 3D, Motion & Interactive Web Engineering System

Implemented in [`src/openclone/motion/`](../../../src/openclone/motion/) and governed by [`skills/motion-design/SKILL.md`](../../../skills/motion-design/SKILL.md).

## 1. Motion Design Tokens & 17 Presets (`tokens.py`)
- **Durations:** `instant (100ms)`, `snap (150ms)`, `fast (220ms)`, `normal (340ms)`, `smooth (480ms)`, `slow (680ms)`, `dramatic (900ms)`.
- **Easings & Springs:** `spring`, `silky_out`, `ease_in_out`, `linear`; spring configs (`snappy`, `gentle`, `tactile`).
- **17 Presets:** `FadeIn`, `FadeOut`, `SlideUp`, `SlideDown`, `SlideLeft`, `SlideRight`, `ScaleIn`, `ScaleOut`, `Reveal`, `BlurIn`, `BlurOut`, `Stagger`, `Parallax`, `Morph`, `Spring`, `Magnetic`, `Rotate3D`.

## 2. 3D, Scroll, Parallax, Filters & Motion QA (`engine.py`)
- **3D Technology Selection (`recommend_3d_technology`):** Recommends CSS 3D Transforms for card tilt/flip/depth, Three.js + React Three Fiber + Drei for React configurators, and enforces polygon budgets, lazy loading, mobile fallbacks, and resource cleanup.
- **Scroll & Parallax (`get_scroll_engineering_spec`):** Smooth scrolling, direction detection (`UP`, `DOWN`, `STOPPED`, `STARTED`), `IntersectionObserver` reveals, and mobile fallbacks.
- **Visual Filters & Transitions (`get_visual_filters_and_transitions`):** Progressive blur, grayscale-to-color, clip-path reveals, and conflict-free route/modal/tab transitions.
- **Interactive Content Filtering (`filter_content_items`):** Real data-backed category/query/sort filtering with empty-state handling.
- **Responsive Motion Policy (`get_responsive_motion_policy`):** Separates desktop pointer tilt/magnetic rules from touch-first mobile rules.
- **Motion QA (`run_motion_qa`):** Verifies `prefers-reduced-motion`, `IntersectionObserver`, GPU 3D transforms, and zero layout-thrashing keyframes (`width`/`height`/`top`/`left`/`margin`).
