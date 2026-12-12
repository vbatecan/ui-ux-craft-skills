# Web Component Open & Close Choreography

Open and close animations for interactive controls should feel **immediate, origin-anchored, and asymmetric**—never sluggish, centered arbitrarily, or scaled from `0`.

## The 7 Open / Close Laws

1. **Never Scale From `0`:** Start popovers, dropdowns, tooltips, and dialogs at `scale(0.94)`–`scale(0.97)` + `opacity: 0`.
2. **Asymmetric Timing (Open != Close):**
   - **Open:** `140–240ms`, crisp `ease-out` (`cubic-bezier(0.16, 1, 0.3, 1)`) or snappy spring.
   - **Close:** **25–35% faster (`90–150ms`)**, minimal travel, **zero bounce**. Get out of the user's way immediately.
3. **Separate Spatial Motion From Effects (Material 3 Model):** Position/scale/radius may use slight spring overshoot (`dampingRatio ~0.8`); opacity, blur, color, and backdrop scrims MUST be critically damped (zero overshoot).
4. **Anchor `transform-origin` to Trigger:** Scale dropdowns/popovers out of their trigger edge (`--radix-popper-transform-origin` / Floating UI placement), never dead center. Only viewport-centered modals scale from `center`.
5. **Short Travel (`4–8px`):** Use subtle `4–8px` offsets on dropdowns, tooltips, and dialogs—reserve `100%` edge slides strictly for edge-locked drawers and sheets.
6. **Interruptible Over Keyframes:** Prefer retargetable CSS transitions or springs so rapid double-clicks/hovers reverse smoothly mid-flight.
7. **`0ms` Rule for High-Frequency Controls:** Repeat keyboard palette triggers (`⌘K`), rapid list hover highlights, and subsequent tooltips once one is already open should skip delay/animation (`0ms`) so motion never slows power users.

---

## Component Open / Close Choreography Matrix

| Component | Open (Enter) | Close (Exit) | Signature Craft Detail |
| :--- | :--- | :--- | :--- |
| **Buttons & Icon Swaps** | `:active` `scale(0.97)` (`80–120ms`); icon swap `scale(0.6->1)` + `blur(2px->0)` (`150ms`) | Release spring to `1.0` (`140ms`) | **Blur-scale swap (`Copy -> ✓`):** Outgoing icon blurs/scales down as incoming check scales in over `150ms`. |
| **Hamburger (`≡` <-> `×`)** | **2-Stage:** Stage 1 (`100ms`) bars collapse to center Y + middle fades; Stage 2 (`110ms`) rotate `±45°` | Invert delays: un-rotate `0°` (`100ms`) -> expand bars (`110ms`) | Two-stage collapse-then-rotate (or SVG `stroke-dashoffset` morph) avoids tangled bars mid-transition. |
| **Dropdowns & Selects** | `scale(0.95->1)`, `opacity(0->1)`, `4–6px` directional offset, `140–170ms`, anchored `transform-origin` | `scale(1->0.97)`, `opacity(1->0)`, `100–120ms` | **`safePolygon` hover triangle** (Floating UI / Radix) keeps nested submenus open when moving cursor diagonally. |
| **Popovers & Flyouts** | `scale(0.95->1)` + `opacity` from collision-resolved placement (`160–200ms`) | `scale(1->0.96)` + `opacity` (`110–140ms`) | Flip `transform-origin` automatically when collision detection moves popover from bottom to top. |
| **Tooltips** | First hover: `300–500ms` delay -> `scale(0.96->1)` + `opacity` (`100–120ms`) | `80–100ms` fade; `300ms` cooldown | **Warmup / Skipped-Delay:** Once one tooltip opens, hovering sibling triggers switches in **`0ms` (`[data-instant]`)** with zero fade lag. |
| **Modals & Dialogs** | Surface `scale(0.96->1)` + `y: 6px->0` (`200–240ms`); Backdrop scrim `opacity` (`150ms`) | Surface `scale(1->0.97)` + `opacity` (`120–150ms`) | Decouple backdrop scrim fade from dialog surface transform so scrim never lags. |
| **Drawers & Sheets** | Slide `100% -> 0` (`260–320ms` spring); optional page scale `0.96` + top radius (`vaul`) | 1:1 drag + fling velocity (`>500px/s` or `>35%`), `180–220ms` | Rubber-band overdrag past boundary + velocity-projected close. |
| **Accordions / `<details>`** | `block-size: 0 -> auto` (`240ms ease-out`) + chevron `rotate(180deg)` + opacity fade | `auto -> 0` (`180–200ms`) + chevron `0deg` | Zero-JS `interpolate-size: allow-keywords` + `::details-content` (or `grid-template-rows: 0fr -> 1fr`). |
| **Tabs & Segmented** | Shared sliding pill (`layoutId` / FLIP, `200–240ms` spring) | Directional panel slide (`x: ±12px`) | Direction matches index delta (`next > prev` slides left; `next < prev` slides right). |
| **Morphing Mega-Menu** | First open: `scale(0.96->1)` (`180ms`); Tab switch: **morph single container width/height** (`240ms`) | `scale(1->0.97)` (`130ms`) | **Stripe Pattern:** Resize one shared popover shell with directional content crossfade—never close A then open B. |
| **Switch / Checkbox / Radio** | Switch thumb widens slightly on press before sliding (`180ms`); Checkbox SVG `stroke-dashoffset` draw (`180ms`) | Crisp uncheck / reverse spring (`120ms`) | Press thumb stretch gives physical resistance before toggling state. |
| **Toasts (Sonner Pattern)** | Edge slide + CSS-variable stack push (`--y`, `--scale` decaying `0.05`/item) | Velocity swipe-to-dismiss or `200ms` slide/fade | Interruptible CSS transitions retarget mid-flight; hovering fans stack open (`[data-expanded]`). |
| **Command Palette (`⌘K`)** | `scale(0.98->1)` + `opacity` (`120–150ms`) | `90–100ms` (or `0ms` instant) | Focus search input on frame 0—never block typing until open animation finishes. |

---

## Modern Zero-JS CSS Recipes

### Native `<dialog>` / `[popover]` (`@starting-style` + `allow-discrete`)
```css
dialog {
  opacity: 0;
  transform: translateY(6px) scale(0.96);
  transition:
    opacity 140ms ease-out,
    transform 140ms ease-out,
    overlay 140ms allow-discrete,
    display 140ms allow-discrete;
}

dialog[open] {
  opacity: 1;
  transform: translateY(0) scale(1);
  transition-duration: 220ms;
  transition-timing-function: cubic-bezier(0.16, 1, 0.3, 1);
}

@starting-style {
  dialog[open] {
    opacity: 0;
    transform: translateY(6px) scale(0.96);
  }
}

@media (prefers-reduced-motion: reduce) {
  dialog, dialog[open] { transform: none; transition-duration: 120ms; }
}
```

### Zero-JS `<details>` Accordion (`interpolate-size` + `::details-content`)
```css
:root { interpolate-size: allow-keywords; }

details::details-content {
  overflow: hidden;
  block-size: 0;
  opacity: 0;
  transition:
    block-size 240ms cubic-bezier(0.16, 1, 0.3, 1),
    opacity 180ms ease-out,
    content-visibility 240ms allow-discrete;
}

details[open]::details-content {
  block-size: auto;
  opacity: 1;
}

@starting-style {
  details[open]::details-content { block-size: 0; opacity: 0; }
}
```
*(Universal fallback when `::details-content` is unavailable: animate `grid-template-rows: 0fr -> 1fr` on a child container with `overflow: hidden`.)*

### Two-Stage Hamburger (`≡` <-> `×`) Delay Inversion
```css
.burger[aria-expanded="true"] .bar {
  transition: top 100ms ease-out 0ms, transform 110ms cubic-bezier(0.16, 1, 0.3, 1) 100ms, opacity 90ms ease-out;
}
.burger[aria-expanded="false"] .bar {
  transition: transform 100ms ease-out 0ms, top 110ms cubic-bezier(0.16, 1, 0.3, 1) 100ms, opacity 100ms ease-out 100ms;
}
```

---

## Inline Reveal, Click-to-Edit & Sibling Reflow Choreography

Abrupt "sudden pop" bugs happen when clicking a card, disclosure row, or `+ Add` button swaps static UI for a tall form in 1 frame—teleporting every section below it. Fix this at **both the UX architecture layer and the motion layer**.

### 1. The Shift-Threshold Rule (Decide *Before* Animating)

| Delta / Complexity | Right UX Pattern | Why |
| :--- | :--- | :--- |
| **`1` field / same box size** (title, notes, payment instructions) | **Same-Box-Model Inline Edit** | Text never shifts `1px`; only a compact action bar reveals smoothly underneath. |
| **`1–3` compact fields / `<180px` delta** (`+ Add Line Item`, `+ Add Section`, short table disclosure) | **Measured Height Reveal or Button-to-Card Morph** | Keeps context in flow while lower siblings glide down cleanly instead of teleporting. |
| **`>=4` fields or `>200px` vertical push** (e.g., 7-field `BILL TO` address form) | **Promote Out of Flow -> Anchored Popover, Side Drawer, or Dialog** (or compact 2-column grid if inline is mandatory) | Pushing an entire workspace `400px` down breaks visual orientation and hides downstream content (especially beside a live preview). |

### 2. Fixing All 5 Sudden-Pop Patterns

| Sudden-Pop Pattern | Root Cause | Craft Fix |
| :--- | :--- | :--- |
| **Tall Multi-Field Click-to-Edit** (e.g., `BILL TO` address card) | Inline 7-field stack violently pushes every section below out of view in 1 frame. | Prefer an **anchored popover / side sheet / modal** so surrounding layout stays 100% static. If kept inline, compact into a 2-column grid inside a `useMeasure` spring height container (`bounce: 0`, `240–280ms`). |
| **Collapsible Disclosure / Table** (e.g., `Linked Activity Records`) | Mounting/unmounting table rows snaps sibling heights in 1 frame. | Interpolate height via `interpolate-size: allow-keywords` or `grid-template-rows: 0fr -> 1fr` with `overflow: hidden` + chevron `rotate(180deg)`. Open `220–260ms ease-out`; close `160–190ms` with faster inner opacity fade-out (`100ms`) so text never visibly clips. |
| **Button -> Inline Form Swap** (e.g., `+ Add Line Item`, `+ Add Section`) | Destroying the trigger button and mounting an unrelated bordered card breaks spatial continuity. | **Morph one container** (`LayoutGroup` + shared `layoutId`, putting `layout="position"` on labels so text never stretches) OR animate a `0 -> bounds.height` reveal wrapper (`overflow: hidden`). Fade inputs in (`opacity: 0->1, y: 4px->0`, `140ms`) and `autoFocus` field 1 on frame 0. |
| **Single-Field Text / Textarea Edit** (e.g., `Notes`, `Payment instructions`) | Swapping static `<p>` for a taller padded `<textarea>` + footer shifts box geometry on click. | **Border-First / Same-Box-Model Pattern (Linear / Stripe):** Match font, line-height, padding, and a transparent `1px` border (`1px solid transparent` -> hover tint -> focus border) + CSS `field-sizing: content` so the text moves **`0px`**. Animate only the `Cancel / Save` footer row (`0 -> auto`, `160–200ms`); support `⌘Enter` commit + `Esc` cancel. |
| **Collapse-Above + Open-Below Scroll Jump** (clicking `Notes` while `Payment instructions` is open) | Upper section shrinks while lower section opens, pulling the clicked section upward away from the pointer. | Allow independent open states when harmless, OR set `overflow-anchor: none` on the list, record `header.getBoundingClientRect().top` before toggle, and compensate `window.scrollBy({ top: endY - startY })` (or `scrollIntoView({ block: 'nearest' })`) so the clicked header stays pinned. |

### 3. Production Recipes

#### Dynamic-Height Inline Form (`useMeasure` + Sibling Reflow)
```tsx
import { motion } from "motion/react";
import useMeasure from "react-use-measure";

export function SmoothInlinePanel({ open, children }: { open: boolean; children: React.ReactNode }) {
  const [ref, { height }] = useMeasure();
  return (
    <motion.div
      initial={false}
      animate={{ height: open ? height : 0, opacity: open ? 1 : 0 }}
      transition={{ type: "spring", duration: open ? 0.26 : 0.18, bounce: 0 }}
      style={{ overflow: "hidden" }}
      aria-hidden={!open}
    >
      <div ref={ref}>{children}</div>
    </motion.div>
  );
}
```
*(Wrap lower sibling blocks in `<motion.div layout="position">` when combining with `layoutId` morphs, or use `@formkit/auto-animate` for zero-config sibling list reflow.)*

#### Zero-Shift Same-Box-Model Click-to-Edit (`field-sizing: content`)
```css
.inline-note {
  width: 100%;
  font: inherit;
  line-height: inherit;
  padding: 8px 10px;
  border: 1px solid transparent;
  border-radius: 8px;
  background: transparent;
  resize: none;
  field-sizing: content; /* Grows with text, zero jump between read/edit */
  transition: background-color 140ms ease, border-color 140ms ease;
}
.inline-note:hover { background: oklch(0% 0 0 / 0.03); }
.inline-note:focus { background: var(--surface-elevated); border-color: var(--border-strong); outline: none; }
```
