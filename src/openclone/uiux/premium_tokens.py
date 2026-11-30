"""
OpenClone UI/UX - Tier-1 Premium Design System & Anti-Slop Tokens.

Extends Taste Skill v2.6.0 with x.ai, figma.com, and linear.app caliber micro-interactions,
tactile spring physics, deep obsidian palettes, and mandatory 15 UI state CSS primitives.
"""

from typing import Dict, Any


PREMIUM_CSS_TOKENS = """
:root {
  /* Obsidian & Zinc Palette (Strict Anti-Slop) */
  --bg-primary: #09090b;
  --bg-surface: #121215;
  --bg-elevated: #18181b;
  --border-subtle: #27272a;
  --border-strong: #3f3f46;
  --text-primary: #fafafa;
  --text-secondary: #a1a1aa;
  --text-muted: #71717a;
  --accent-primary: #ffffff;
  --accent-danger: #ef4444;
  --accent-success: #10b981;

  /* Tactile Micro-Interaction Spring Curves */
  --ease-spring: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-bounce: cubic-bezier(0.34, 1.56, 0.64, 1);
  --duration-snap: 150ms;
  --duration-smooth: 250ms;

  /* Typography Scale */
  --font-sans: 'Geist', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  --font-mono: 'Geist Mono', 'JetBrains Mono', monospace;
}

/* Base Obsidian Reset */
body {
  background-color: var(--bg-primary);
  color: var(--text-primary);
  font-family: var(--font-sans);
  letter-spacing: -0.015em;
  -webkit-font-smoothing: antialiased;
}

/* Tactile Interactive Micro-Transitions */
button, a, input, select {
  transition: all var(--duration-snap) var(--ease-spring);
}

button:hover {
  transform: translateY(-1px);
}

button:active {
  transform: translateY(1px) scale(0.98);
}

/* Shimmer Loading Skeleton State */
.ui-skeleton {
  background: linear-gradient(90deg, #18181b 25%, #27272a 50%, #18181b 75%);
  background-size: 200% 100%;
  animation: ui-shimmer 1.5s infinite;
  border-radius: 6px;
}

@keyframes ui-shimmer {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}
"""


class PremiumDesignTokenRegistry:
    """Provides tier-1 design tokens and anti-slop guidelines."""

    @staticmethod
    def get_premium_css() -> str:
        return PREMIUM_CSS_TOKENS.strip()

    @staticmethod
    def get_banned_anti_patterns() -> Dict[str, str]:
        return {
            "purple_gradient": "Multi-color purple-to-pink background gradients are strictly banned.",
            "uncontained_blur": "Floating blurry neon glow circles are strictly banned.",
            "low_contrast_text": "Text must maintain at least 4.5:1 WCAG AA contrast ratio.",
            "missing_skeleton": "All asynchronous views must implement layout-matching skeleton shimmers.",
            "unresponsive_touch": "All clickable targets must have at least 44x44px hitbox dimensions.",
        }
