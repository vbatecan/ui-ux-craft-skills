# Web Premium Micro-Interactions (All 11 Patterns)

Micro-interactions make a frontend feel cohesive without redesigning your layout. Every pattern below specifies **when to use**, **when to skip**, **accessibility/reduced-motion behavior**, and a **clean implementation blueprint**.

---

## 01. Animated Theme Switching (Tier 3)

Expand the new theme smoothly from the theme toggle button's exact coordinates via the **View Transitions API**, instead of jarring partial CSS transitions where borders and backgrounds change out of sync.

- **Use when:** Apps with a visible light/dark theme toggle.
- **Skip / Degrade when:** `prefers-reduced-motion: reduce` or browsers without `document.startViewTransition` -> switch class immediately with zero flash.

```ts
export async function toggleThemeWithReveal(
  triggerEl: HTMLElement,
  applyTheme: () => void
) {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!document.startViewTransition || reduced) {
    applyTheme();
    return;
  }

  const { left, top, width, height } = triggerEl.getBoundingClientRect();
  const x = left + width / 2;
  const y = top + height / 2;
  const maxRadius = Math.hypot(
    Math.max(x, window.innerWidth - x),
    Math.max(y, window.innerHeight - y)
  );

  // Note: flush reactive DOM updates synchronously inside the callback
  // (React: flushSync(() => setTheme(...)); Vue: await nextTick(); Svelte: tick()).
  const transition = document.startViewTransition(async () => {
    await applyTheme();
  });
  await transition.ready;

  document.documentElement.animate(
    {
      clipPath: [
        `circle(0px at ${x}px ${y}px)`,
        `circle(${maxRadius}px at ${x}px ${y}px)`,
      ],
    },
    {
      duration: 500,
      easing: 'cubic-bezier(0.22, 1, 0.36, 1)',
      pseudoElement: '::view-transition-new(root)',
    }
  );
}
```
Required CSS so snapshots do not crossfade against the clip-path:
```css
::view-transition-old(root),
::view-transition-new(root) {
  animation: none;
  mix-blend-mode: normal;
}
```

---

## 02. Connected Progress Indicators (Tier 2)

Replace disconnected static dots or abrupt step jumps with continuously linked indicators where the connecting line animates smoothly from the completed step into the next node (`fill -> next node · 220ms`), or slides as an active pill (`layoutId`).

- **Without vs. With:** *Without:* Step icon snaps to checkmark while the connecting line stays static grey. *With:* Line fills smoothly into the next circle over `220ms` (`scaleY` vertical / `scaleX` horizontal) so progress feels continuous.
- **Use when:** Multi-step onboarding/checkout wizards, carousels, segmented tab bars.
- **Implementation:** Animate connector fill via `transform: scaleX(progress)` / `scaleY(progress)` with `transform-origin: left` / `top` (GPU-only, zero layout thrash) and set `aria-current="step"` on the active step.

---

## 03. Skeleton Screens & Skeleton-to-Content Transition (Tier 2)

Show the exact wireframe geometry of incoming content instead of a generic spinner, then crossfade cleanly into real content with **zero layout shift**.

- **Grace Delay (`150–300ms`):** Delay showing skeletons on fast connections so cached/fast responses never flicker a 1-frame wireframe.
- **Zero-CLS Geometry Lock:** Skeleton text lines must match real `line-height`, avatars match exact pixel box, cards preserve `aspect-ratio`.
- **Smooth Swap:** Crossfade (`opacity: 0 -> 1` over `180–220ms`) with subtle settle (`y: 4px -> 0`); set `aria-busy="true"` while loading and remove it on swap.
- **Reduced Motion:** Swap animated shimmer gradient for a calm static neutral surface fill.

---

## 04. Real-Time Input Feedback (Tier 2)

Guide users live as they type rather than waiting for Submit to reveal unmet rules.

- **Without vs. With:** *Without:* Strength meter and checklist stay blank until Submit is clicked. *With:* Strength bar (`Weak -> Fair -> Good -> Strong`) and requirement checkmarks (`12+ characters`, `Contains a number`, `Contains a symbol`) update live on every keystroke, while negative error states ("Invalid email") wait for **`blur`** or **submit** and clear immediately once fixed ("Reward Early, Punish Late").
- **Helpful Real-Time Cues:** Live segmented strength bar, real-time rule checklist turning green, character count (`tabular-nums`) appearing near limit, subtle `translateX` horizontal shake (`280ms`, `±6px`) on invalid submit (disabled under `prefers-reduced-motion`).
- **Accessibility:** Link error/status text via `aria-describedby` and `aria-invalid="true"`.

---

## 05. Elastic Overscroll (Tier 2)

Tactile spring stretch at the edge of carousels, pull headers, or drag sheets.

- **Web Caution:** Never hijack native document vertical scrolling on standard web pages. Apply custom elastic overscroll only inside bounded components (horizontal rails, drag sheets, zoomable canvases) using the rubber-band formula from `motion-and-physics.md` and CSS `overscroll-behavior: contain`.

---

## 06. Swipe-to-Action (Tier 2 — Touch + Desktop Parity Mandatory)

Horizontal row swipe that progressively reveals contextual actions (`drag · reveal · snap`) rather than popping a button in all at once, then smoothly collapses row height so sibling rows glide upward cleanly.

- **Without vs. With:** *Without:* Swiping snaps the Archive button into view abruptly. *With:* Action width/opacity tracks finger drag smoothly, snaps on commit, slides lower rows up cleanly, and triggers a 5-second Undo toast.
- **Use when:** Touch feeds, inbox lists, notifications, mobile shopping carts.
- **Skip when:** Wide horizontal-scrolling data tables (swipe conflicts with table pan) or immutable financial/audit records.
- **Mandatory Desktop Parity:** Swipe is invisible to mouse/keyboard users. ALWAYS expose hover/focus action buttons or a `⋮` menu on `@media (hover: hover)` viewports, and pair destructive swipes with a 5-second **Undo** toast (`sonner` / `vue-sonner` / `svelte-sonner`) rather than silent permanent loss.

---

## 07. Hold-to-Confirm (Tier 3)

Press-and-hold left-to-right progress fill with live countdown (`hold 1.2 s · early release cancels`, e.g., `1.2 s -> 0.7 s -> ✓ Deleted`)—preventing accidental single clicks on destructive actions without forcing an extra modal round-trip.

- **Use when:** Deleting a project/item, cancelling a live stream, executing a market order, resetting an environment.
- **Skip when:** Catastrophic org/account deletion (use a **type-to-confirm** modal listing exact blast radius instead—hold is too easy to complete without reading consequences).
- **Mandatory Accessibility:** Support `pointerdown`/`pointerup`/`pointerleave` AND keyboard hold (`Space`/`Enter` keydown/keyup) OR expose a clear secondary confirm dialog for switch-control/screen-reader users. Animate fill via `transform: scaleX()` or SVG `stroke-dashoffset`.

---

## 08. Selection-Aware Floating Toolbar (Tier 2)

A compact contextual pill with directional pointer anchored directly above highlighted text (`anchor = selection bounds`) or active multi-selections.

- **Use when:** Rich text editors, document reviewers, annotations, bulk-selectable boards/tables.
- **Implementation:** Use **`@floating-ui/react`** (`@floating-ui/vue` in Vue, `@floating-ui/dom` in Svelte/vanilla) (`useFloating` + `offset`, `flip`, `shift`, `arrow`) with a **virtual element** derived from `window.getSelection()?.getRangeAt(0).getBoundingClientRect()`. Animate from anchor origin (`scale: 0.96 -> 1`, `160ms`).
- **Multi-Select Lists:** Dock a floating action bar at `bottom: max(20px, env(safe-area-inset-bottom))` showing selected count (`tabular-nums`), bulk actions, and `Esc` to clear.

---

## 09. Particle Burst Feedback (Tier 3 — Rare Milestones Only)

Short decorative ring of micro-sparks/dots (`decorative · fades in 350 ms`, `<20–30` lightweight particles) radiating cleanly from a completed checkbox or milestone trigger.

- **Use when:** High-value milestones (checkout completed, first project deployed, onboarding finished, optional task completion in consumer productivity apps).
- **NEVER use when:** Routine enterprise clicks, every form save, or anywhere inside dense billing/audit dashboards.
- **Guardrails:** Strictly gate with `!prefersReducedMotion`, render via lightweight `<canvas>` (`canvas-confetti`) or `<=16` SVG/CSS transform particles with `pointer-events: none` so it never causes layout work or blocks clicks.

---

## 10. Multi-Selection Stacking (Tier 3)

When dragging multiple selected files/cards (e.g., 3 selected tiles toward an Archive folder), gather their real thumbnails into a **fanned, layered visual stack** with a top-right count badge (`3`) instead of a generic `"3 files"` text pill.

- **Use when:** Media galleries, file managers, asset libraries, Kanban boards.
- **Skip when:** Dense enterprise tables or text-heavy lists (use clean row checkboxes + bottom selection toolbar instead).

---

## 11. Animated Empty-State Transition (Tier 2)

Smoothly sequence exiting the last item into revealing the empty state (`collapse 200 ms -> rise 220 ms`) instead of snapping abruptly to a blank screen.

- **Without vs. With:** *Without:* Checking the final task snaps immediately to `"You're all caught up"`. *With:* Checked row confirms green, smoothly collapses (`200ms`), then empty-state icon, message, and CTA rise gently into place (`220ms`).
- **Implementation:** Wrap list vs. empty state in Motion `<AnimatePresence mode="popLayout">` (Vue `<Transition mode="out-in">` or `motion-v` `<AnimatePresence>`; Svelte `in:fade`/`out:fade`) so the screen never flashes a blank void.
- **Content Rule:** Every empty state needs: (1) concise explanation of *why* it is empty (zero items vs. zero search matches), and (2) **one clear primary CTA** (e.g., `"Create invoice"` or `"View completed tasks"`).
