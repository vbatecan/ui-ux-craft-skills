# Web UX Psychology Laws & Anti-Dark-Pattern Ethics

Translate behavioral principles into concrete engineering budgets—and enforce hard ethical boundaries against manipulative UI.

---

## 1. Doherty Threshold (Tier 1)

Productivity and immersion soar when computer and user interact at a pace **under 400ms** so neither waits on the other.

| Latency Window | User Perception | Engineering Strategy |
| :--- | :--- | :--- |
| `< 100ms` | Instantaneous | Immediate CSS `:active` press state, optimistic toggles, client-side state updates. |
| `100–400ms` | Responsive | Prefetch on hover/focus (Next.js/TanStack Query), route transitions, no skeleton flash yet. |
| `400ms–1.5s` | Noticeable wait | Show geometry-matched skeleton screen after `150–300ms` grace period; stream partial UI. |
| `> 1.5s` | Slow async job | Show honest progress bar, streaming output, or step-by-step status (**Labour Illusion**). |

---

## 2. Fitts's Law (Tier 1)

Time to acquire a target depends on **target size** and **distance** from the pointer/thumb.

- **Minimum Interactive Target Size:** `>= 40×40px` desktop comfortable (`>= 44×44px` on touch/mobile web; WCAG 2.2 Target Size AA floor is `24×24px`, never ship tiny `16px` icon buttons without padding!).
- **Expand Hit Area Without Bloating Visuals:** Keep a crisp `16–20px` icon visually, but give its `<button>` a `min-w-11 min-h-11` hit box or an invisible `::after` hit-slop pseudo-element.
- **Spatial Placement:** Place high-frequency actions close to context (inline row actions, selection floating toolbar) and pin persistent navigation to viewport edges (infinite target depth on desktop edges; bottom thumb zone on mobile web).
- **Reverse Fitts's Law (Intentional Friction):** Keep destructive actions (Delete, Reset) physically separated from primary confirmation buttons to prevent accidental clicks.

---

## 3. Von Restorff Effect (Isolation Effect) (Tier 1)

When multiple similar objects are present, the **one that differs visually** is remembered and spotted fastest.

- **Engineering Rule:** Allow **at most ONE primary filled accent button** per viewport region/modal/card. Demote competing buttons to secondary outline or ghost variants (reinforces the **60:30:10** rule).
- **Danger:** Styling 4 buttons on a toolbar in bright saturated colors cancels the isolation effect completely.

---

## 4. Change Blindness (Tier 2)

Users focused on one area of a large monitor routinely miss quiet updates happening in a peripheral corner (like a tiny header cart badge incrementing from `2` to `3`).

- **How to Bridge Attention:**
  - Spatial motion cue connecting origin to destination (e.g., subtle item fly-to-cart or spring-bounce on destination badge + rolling number).
  - Focus-proximal feedback: in-place button morph (`"Add to cart"` -> `"Added ✓"`), brief row highlight fade (`bg-accent/15 -> transparent` over `800ms`), or non-blocking toast (`sonner`) with clear action.
- **Avoid:** Overly aggressive full-screen flashes or auto-scrolling away from the user's current reading position.

---

## 5. Labour Illusion (Tier 2 — Strict Honesty Rule)

When a task genuinely takes several seconds (AI analysis, multi-provider flight aggregation, security scan, large export), exposing real intermediate steps (`"Scanning 42 invoices…" -> "Reconciling tax lines…" -> "Building PDF…"`) builds far more user trust than an opaque spinner.

- **HARD ETHICAL RULE:** **NEVER inject artificial `setTimeout` delays** on fast operations to "feel thorough." Faking work violates the **Doherty Threshold**, wastes user time, and breaks trust the moment users notice. Only visualize *real* backend stages or streamed events.

---

## 6. Peak-End Rule (Tier 2)

Users remember an experience predominantly by its **emotional peak** (best or worst moment) and its **ending**, not the average of every click.

- **Where to Invest Polish:**
  1. **Onboarding first win ("Aha" moment):** Fast, frictionless first meaningful output.
  2. **Completion / Milestone endings:** Crisp checkout confirmation, smooth celebratory checkmark/subtle burst, clear next step.
  3. **Error recovery (preventing negative peaks):** Preserve user form input on network error, explain *what happened* in plain language, and provide a one-click retry.

---

## 7. Dark Patterns — Mandatory Refusal Checklist (Tier 1 Anti-Pattern)

A **dark pattern** is UI engineered to trick users into unintended actions. **Refuse to implement these patterns** when requested; immediately propose the ethical alternative:

| Dark Pattern | Example to Refuse | Ethical Alternative |
| :--- | :--- | :--- |
| **Confirmshaming** | `"No thanks, I hate saving money"` | Neutral decline copy: `"No thanks"` / `"Keep free plan"`. |
| **Roach Motel** | 1-click signup, phone-call-only or hidden low-contrast `"Cancel"` | Prominent, WCAG AA (`>=4.5:1`) self-serve cancellation (optional honest pause offer). |
| **Pre-Checked Upsells / Sneak into Basket** | Pre-checked paid warranty, annual add-on, or marketing spam | Unchecked opt-in with transparent price delta and clear savings math. |
| **Fake Urgency / Scarcity** | Resetting fake countdown timers, fabricated `"Only 2 left!"` | Display timers/stock ONLY when backed by real server inventory or genuine expiration. |
| **Trick Questions / Double Negatives** | `"Uncheck to not opt out of partner emails"` | Plain positive opt-in phrasing: `"Email me product updates"`. |
| **Misdirection / Disguised Ads** | Fake `"Download"` ads or swapped Cancel/Confirm visual weight | Honest visual hierarchy where the user's safest/intended choice is unmistakable. |
| **Artificial Delays** | Fake progress bars slowing down instant cancellations/exports | Instant execution or honest real-time status. |
