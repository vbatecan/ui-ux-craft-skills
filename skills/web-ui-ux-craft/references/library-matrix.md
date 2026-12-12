# Web UI/UX Library & Native CSS Matrix

## Native-First Decision Rule

Reach for **built-in CSS / Web APIs first** whenever they solve the problem cleanly with zero JS bundle cost. Reach for a **library** when you need complex ARIA state machines, focus trapping, collision-aware positioning, spring gesture physics, or cross-browser layout animations.

| Need | Prefer Zero-Dep Native CSS / Web API | Reach for a Library When… |
| :--- | :--- | :--- |
| Concentric radius, 4-pt grid, OKLCH, elevation | CSS custom properties + `calc()` + `oklch()` | Design system token compilation (Tailwind v4 / Style Dictionary) |
| Tabular numbers, widows, truncation, ligatures | `tabular-nums`, `text-wrap: pretty/balance`, `line-clamp`, `font-variant-ligatures` | Middle-truncation of filenames/hashes |
| Safe areas & mobile height | `viewport-fit=cover`, `env(safe-area-inset-*)`, `100dvh` | — |
| Simple scroll snapping | `scroll-snap-type: x mandatory` | Prev/next controls, dot sync, desktop mouse drag (`embla-carousel`) |
| Theme switch reveal / route transitions | View Transitions API (`document.startViewTransition`) | Complex interruptible element-to-element springs (`motion`) |
| Hover/press micro-transitions | CSS `transition: transform` + `cubic-bezier()` | Interruptible velocity-preserving springs & `layoutId` |
| Dialogs, Comboboxes, Command Palettes, Drawers | `<dialog>` / Popover API for simple non-animated popups | Accessible keyboard/ARIA state, focus trap, swipe/fling physics |

---

## Multi-Framework Curated Library Matrix

| Capability | Modern CSS / Vanilla | React / Next.js | Vue / Nuxt | Svelte / SvelteKit |
| :--- | :--- | :--- | :--- | :--- |
| **Motion & Springs** | CSS transitions, `linear()`, Web Animations API, View Transitions API | `motion` (formerly Framer Motion) | `motion-v` | Built-in `svelte/motion` (`Spring`, `Tween`) & `svelte/transition` (`crossfade`, `fly`) |
| **Headless Accessible Primitives** | HTML Popover API, `<dialog>` | `@base-ui/react`, `radix-ui`, React Aria, shadcn/ui | `reka-ui` (formerly Radix Vue) | `bits-ui`, `melt-ui` |
| **Bottom Sheet / Drawer** | — | `vaul` | `vaul-vue` | `vaul-svelte` |
| **Command Palette (`⌘K`)** | — | `cmdk` | `reka-ui` + search modal / `vue-command-palette` | `cmdk-sv` / `bits-ui` |
| **Combobox / Autocomplete** | `<datalist>` (basic only) | `@base-ui/react` Combobox, `cmdk`, React Aria | `reka-ui` Combobox | `bits-ui` Combobox |
| **Floating Toolbar / Positioning** | CSS Anchor Positioning (progressive) | `@floating-ui/react` | `@floating-ui/vue` | `@floating-ui/dom` |
| **Rolling Numbers** | — | `@number-flow/react` | `@number-flow/vue` | `@number-flow/svelte` |
| **Carousels & Scroll Snap** | `scroll-snap-type` | `embla-carousel-react` | `embla-carousel-vue` | `embla-carousel-svelte` |
| **Lightbox / Media Viewer** | `photoswipe` | `yet-another-react-lightbox` or `photoswipe` | `photoswipe` | `photoswipe` |
| **Toasts & Undo Feedback** | — | `sonner` | `vue-sonner` | `svelte-sonner` |
| **Optimistic Async State** | `fetch` + rollback | React 19 `useOptimistic` + `@tanstack/react-query` | `@tanstack/vue-query` + VueUse | `@tanstack/svelte-query` / SvelteKit `enhance` |
| **Particle Burst (Milestones)** | Lightweight `<canvas>` / SVG | `canvas-confetti` | `canvas-confetti` | `canvas-confetti` |
| **Gestures (Swipe / Drag / Fling)** | Pointer Events API | `motion` drag or `@use-gesture/react` | `motion-v` or `@vueuse/gesture` | Svelte actions + Pointer Events |
| **3D Scenes & WebGL (Flagship)** | `three` + raw GLSL / `ogl` | `@react-three/fiber` + `@react-three/drei` | `@tresjs/core` + `@tresjs/cientos` (TresJS) | `@threlte/core` + `@threlte/extras` (Threlte) |
| **Scroll Choreography & Smooth Scroll** | CSS Scroll-Driven Animations (`animation-timeline: scroll()`) | `gsap` (`ScrollTrigger`) + `lenis` | `gsap` (`ScrollTrigger`) + `lenis` | `gsap` (`ScrollTrigger`) + `lenis` |
| **Rigid-Body / Tether Physics** | `matter-js` (2D) / `@dimforge/rapier2d-compat` | `@react-three/rapier` (3D) or `matter-js` (2D) | Rapier WASM / `matter-js` | `@threlte/rapier` or `matter-js` |

---

## Bundle & Performance Hygiene

1. **Lazy-load heavy optional interactions:** Dynamically import `photoswipe`, `canvas-confetti`, and `cmdk` dialogs on user intent (`import()` on click / `⌘K` press) so initial page load stays fast (**Doherty Threshold**).
2. **Use Motion's `LazyMotion` (`domAnimation` / `domMax`)** in React when bundle size is tight.
3. **Never stack redundant animation runtimes:** Pick ONE motion engine per app (e.g., `motion` in React, `motion-v` in Vue, built-in `svelte/motion` in Svelte) plus native CSS for simple micro-transitions.
