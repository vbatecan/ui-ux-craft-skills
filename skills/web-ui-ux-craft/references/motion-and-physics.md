# Web Motion Physics, Principles & Transitions

Great web motion feels **responsive, physical, and interruptible**—never sluggish or theatrical.

### Timing & Spring Calibration Baseline
- **Micro-feedback (hover, press, checkbox, toggle):** `100–160ms` (or snappy spring: `stiffness: 500, damping: 32`).
- **Component transitions (popover, dropdown, tab indicator, morph):** `180–260ms` (or smooth spring: `stiffness: 380, damping: 30`).
- **Layout / overlay entrances (drawer, modal, route zoom):** `240–350ms` (exits should be `20–30%` faster than entrances).
- **Preferred CSS easing:** `cubic-bezier(0.22, 1, 0.36, 1)` (crisp ease-out) or `linear()` spring approximations. Avoid `ease-in` on entrances—it feels laggy.
- **Global rule:** Wrap animations in `@media (prefers-reduced-motion: reduce)` and configure framework motion guards: React `motion` / Vue `motion-v` `<MotionConfig reducedMotion="user">`, or Svelte `prefersReducedMotion` (`svelte/reactivity/window`).

---

## 1. Interruptible Motion (Tier 1)

Users change their mind mid-flight—hovering off a menu, double-clicking a toggle, or grabbing a closing drawer.

- **Why keyframes break:** CSS `@keyframes` lock elements onto a fixed timeline; reversing them causes ugly snaps.
- **How to build it:** Use **spring physics** (`motion` / `motion-v` / Svelte `Spring`) or retargetable CSS transitions so velocity carries smoothly into the new target state.
- **Rule:** Never block pointer events during non-critical transitions (`pointer-events: none` only on exiting ghosts, never freeze the whole screen).

---

## 2. Origin Awareness (Tier 2)

Elements should emerge from where the user clicked or tapped—not teleport from an arbitrary viewport center.

- **Popovers & Menus:** Set `transform-origin` dynamically from the anchor side (e.g., Radix/Base UI `--radix-popper-transform-origin` or Floating UI `placement`), scaling from `0.95 -> 1` + `opacity: 0 -> 1`.
- **Click-Origin Reveals (Theme Switch, Ripples, Detail Cards):** Capture `event.clientX`/`clientY` or `trigger.getBoundingClientRect()` and anchor `clip-path` or FLIP coordinates to that exact rect.

```css
.popover[data-side="bottom"] {
  transform-origin: var(--radix-popover-content-transform-origin, top center);
  animation: pop-in 180ms cubic-bezier(0.22, 1, 0.36, 1);
}
```

---

## 3. Shared Element Transition (Tier 2)

Continuously morph a shared visual anchor (thumbnail, tab pill, product card, avatar) between views to preserve spatial orientation.

- **Same-page state transitions (Tabs, Cards -> Modal):** Motion `layoutId="active-pill"` (React) / `motion-v` (Vue) / Svelte `crossfade`.
- **Cross-route / DOM transitions:** Native **View Transitions API** (`document.startViewTransition` + unique `view-transition-name: card-42` on source and target).
- **Skip when:** Unrelated pages with no shared visual object, or when source/target aspect ratios differ wildly (causes ugly distortion—crossfade instead).

---

## 4. Morph (Tier 2)

Transform a trigger in-place (e.g., `"Pay $24"` button -> compact spinner -> `"Paid ✓"`) instead of spawning separate banners or modal spinners.

- **Use when:** Form submissions, copy-to-clipboard, subscribe/save buttons, inline search icon -> input expansion.
- **Critical Details:**
  - Preserve height (`min-h-10`) and prevent sibling layout jumps (either keep button width fixed via `min-w` or spring-animate width with Motion `layout` in an isolated flex slot).
  - Announce status changes to screen readers via `<span className="sr-only" role="status" aria-live="polite">`.

---

## 5. Rolling Numbers (Tier 3)

Vertically roll only the digits that changed, paired with `tabular-nums`.

- **Use when:** Pricing toggle switches (Monthly <-> Annual), KPI stat cards, cart subtotals, vote/like counters, live balances (throttled `>=800ms`).
- **Skip when:** High-frequency telemetry (`>3 updates/sec`, e.g., CPU/frame counters or stock order books—rolling blurs readability; use static `tabular-nums`).
- **Library:** `@number-flow/react`, `@number-flow/vue`, or `@number-flow/svelte` (handles `Intl.NumberFormat`, localization, and `prefers-reduced-motion` natively).

```tsx
import NumberFlow from '@number-flow/react';

<NumberFlow
  value={monthlyTotal}
  format={{ style: 'currency', currency: 'USD' }}
  className="tabular-nums font-semibold"
/>
```

---

## 6. Staggering (Tier 3 — Strict Budget)

Cascading sibling entries create rhythm—and instantly feel slow when abused.

- **Hard Budget:** Step delay `20–40ms` per item; **cap total sequence duration at `<=300ms`** (for 20 items, stagger only the first 6–8 visible items or scale delay down).
- **Skip when:** Returning to an already-loaded route (back navigation), live search filtering, sorting tables, or high-frequency productivity workspaces.

---

## 7. Scroll Snap (Tier 2)

Lock horizontal carousels, image galleries, and card rails cleanly onto whole cards instead of leaving half-clipped items.

- **Use CSS first:** Zero JS needed for basic rails.
- **Skip when:** Free-form vertical document scrolling (mandatory vertical scroll-snap hijacks user scroll control and frustrates desktop mouse-wheel users—use `proximity` or omit on long pages).

```css
.carousel {
  display: flex;
  gap: 16px;
  overflow-x: auto;
  scroll-snap-type: x mandatory;
  scroll-padding-inline: 16px;
  overscroll-behavior-x: contain;
}

.carousel-card {
  flex: 0 0 82%;
  scroll-snap-align: start;
}
```
- **When you need controls/dots/drag on desktop:** Pair with `embla-carousel`.

---

## 8. Rubber Banding (Tier 2)

Apply diminishing resistance when dragging past an edge, then spring back on release.

**Hyperbolic Resistance Formula** (iOS-style):
```ts
// offset: raw overscroll distance (>0), dimension: container size, c: resistance (~0.55)
export function rubberBand(offset: number, dimension: number, c = 0.55): number {
  const abs = Math.abs(offset);
  const damped = (abs * c * dimension) / (dimension + c * abs);
  return Math.sign(offset) * damped;
}
```
- **Use when:** Custom drag-to-dismiss drawers, image lightboxes, swipe cards, interactive sliders.
- **Skip when:** Native browser scrolling already handles overscroll cleanly.

---

## 9. Fling (Tier 2)

Velocity-aware gesture dismissal: a fast, short flick should close a sheet/lightbox/toast even if the user dragged only `25px`.

**Rule:** Trigger dismiss/snap when **EITHER** distance OR velocity exceeds threshold:
```ts
const shouldDismiss =
  offsetY > sheetHeight * 0.35 || (offsetY > 20 && velocityY > 500); // px/sec
```
- Pass the release `velocity` into your spring (`motion` / `vaul`) so motion continues seamlessly from finger speed without halting first.

---

## 10. Anticipation (Tier 3)

A tiny preparatory wind-up before the primary action—most effectively expressed in UI as **tactile press compression** (`scale(0.97)` on `:active` / `whileTap`).

- **Use when:** Primary buttons, interactive cards, icon triggers (`active:scale-[0.97] transition-transform duration-100`).
- **NEVER do:** Insert a `150ms` pre-action wind-up delay before executing a button click or navigation—that sabotages perceived speed and violates **Doherty Threshold**.

---

## 11. Squash and Stretch (Tier 3 — Consumer / Playful Only)

Volume-preserving deformation (`scaleX(1.06) scaleY(0.94)` on impact, reversing slightly during motion) gives objects elastic personality.

- **Use when:** Playful consumer apps, creative tools, onboarding mascots, toggle switches, celebratory FABs.
- **Skip when:** Enterprise SaaS, banking, healthcare, legal, or dense productivity tools—cartoon physics undermines trust.

---

## 12. Exaggeration (Tier 3 — Milestones Only)

Amplified bounce, scale, or visual emphasis highlights rare high-value moments (payment confirmed, streak unlocked, achievement reached).

- **Rule of rarity:** Reserve exaggeration for **Peak-End moments** (`<5%` of interactions). If every hover or save bounces wildly, nothing feels special.
