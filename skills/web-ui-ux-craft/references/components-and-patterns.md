# Web Components & Navigation Patterns

Choose components based on viewport, information hierarchy, and task frequency—never force mobile gestures onto desktop or desktop chrome onto small viewports.

---

## 1. Hamburger Menu (Tier 2 — Strict Overflow Only)

Hiding top-level navigation behind 3 stacked lines slashes feature discoverability and adds an extra tap to every route switch.

- **Desktop:** Do **NOT** use a hamburger menu for primary navigation. Use a persistent top bar or collapsible left sidebar (with clear icons + labels).
- **Mobile Web (`<=5` primary routes):** Prefer a **persistent bottom tab bar** (`>=44×44px` targets, icon + short label, `env(safe-area-inset-bottom)`) over a hamburger drawer.
- **Valid Use:** Overflow / secondary settings / account utilities, or deep editorial sites with 7+ secondary sections where top-level search + priority tabs are already visible.
- **Accessibility:** `aria-expanded`, `aria-controls`, focus trap while open, `Esc` to close, restore focus to trigger on close.

---

## 2. Bottom Sheet (Tier 2)

A slide-up modal surface ideal for mobile web contextual menus, filters, pickers, and quick actions within thumb reach.

- **Use on:** Mobile viewports (`<768px`) as a responsive companion to desktop dialogs/popovers (Dialog on desktop -> Drawer/Bottom Sheet on mobile).
- **Skip on:** Wide desktop monitors (huge horizontal stretching feels awkward; use centered dialog or side sheet instead).
- **Essential Details:**
  - Visible drag handle pill (`36–40px × 4px`), dim backdrop, subtle background scaling (optional), rubber-band overdrag, and **fling velocity dismissal**.
  - Respect `env(safe-area-inset-bottom)` and scroll locking inside nested scrollable bodies.
- **Libraries:** `vaul` (React), `vaul-vue` / Reka UI Drawer (Vue), `vaul-svelte` (Svelte).

```tsx
import { Drawer } from 'vaul';

export function FilterSheet({ children }: { children: React.ReactNode }) {
  return (
    <Drawer.Root shouldScaleBackground>
      <Drawer.Trigger className="min-h-11 px-4 rounded-xl">Filters</Drawer.Trigger>
      <Drawer.Portal>
        <Drawer.Overlay className="fixed inset-0 bg-black/40" />
        <Drawer.Content className="fixed inset-x-0 bottom-0 rounded-t-2xl bg-[var(--surface-2)] pb-[max(1rem,env(safe-area-inset-bottom))]">
          <div className="mx-auto my-3 h-1 w-10 rounded-full bg-current/20" />
          {children}
        </Drawer.Content>
      </Drawer.Portal>
    </Drawer.Root>
  );
}
```

---

## 3. Command Palette (`⌘K` / `Ctrl+K`) (Tier 2)

A keyboard-first modal search bar for jumping to routes, running actions, switching workspaces, or filtering records.

- **Use when:** Productivity SaaS, developer tools, docs sites, or apps with 10+ routes/actions where repeat users live on keyboards.
- **Skip when:** Simple marketing sites, single-purpose consumer flows, or as a substitute for visible primary navigation (casual users rarely discover `⌘K` without a visible search button hint showing the `⌘K` badge).
- **Essential Details:** Instant fuzzy search, arrow-key navigation, grouped sections with keyboard shortcut hints, recent items on empty query, `aria-activedescendant` compliance.
- **Libraries:** `cmdk` (React), `reka-ui` Combobox/Dialog or `vue-command-palette` (Vue), `cmdk-sv` / `bits-ui` (Svelte).

---

## 4. Combobox (Tier 2)

An input combined with a filterable popup listbox (`role="combobox"` + `role="listbox"`).

- **Use when:** Selecting from `>10–15` options (countries, assignees, tags, currencies) or async server-searched entities where a native `<select>` is tedious.
- **Skip when:** `<6` static options (use radio group, segmented control, or simple select).
- **Essential Details:** Debounced async search (`150–250ms`), clear empty state, optional "Create new item" row, full keyboard control (`ArrowUp/Down`, `Enter`, `Esc`, `Home/End`), collision-aware positioning via Floating UI.
- **Libraries:** Base UI (`@base-ui/react`), Radix + `cmdk`, React Aria `ComboBox`, Reka UI `Combobox` (Vue), Bits UI `Combobox` (Svelte).

---

## 5. Breadcrumbs (Tier 2)

A horizontal path trail (`Org / Projects / Billing`) showing location in a hierarchy of **3+ levels**.

- **Use when:** Deep dashboards, e-commerce catalogs, documentation trees, file browsers.
- **Skip when:** Flat 1–2 level apps, linear checkout wizards (use connected step progress instead).
- **Essential Details:**
  - Semantic markup: `<nav aria-label="Breadcrumb"><ol>…</ol></nav>` with `aria-current="page"` on the last non-link segment.
  - On narrow viewports, collapse middle segments into an ellipsis dropdown (`Home / … / Parent / Current`) or show a concise `← Parent` back link to avoid multi-line wrapping.

---

## 6. Lightbox (Tier 2)

Full-screen focused media viewer for photos, diagrams, and galleries.

- **Use when:** Image galleries, product photography, attachments, design previews where inspecting detail matters.
- **Skip when:** Small decorative icons or illustrations with no zoom value.
- **Essential Details:**
  - Animate smoothly from thumbnail origin (shared zoom when supported), dim backdrop (`bg-black/90`), preload previous/next image.
  - Support keyboard (`Esc`, `ArrowLeft/Right`), pinch/wheel zoom, double-click zoom, vertical fling-to-dismiss on touch, and screen-reader captions.
- **Libraries:** `photoswipe` (framework-agnostic, tiny, native-like touch physics), `yet-another-react-lightbox` (React).

---

## 7. Pull to Refresh (Tier 2 — High Web Restraint)

- **Default Web Rule:** **Do NOT build custom pull-to-refresh on standard websites.** Mobile Safari and Chrome already provide native pull-to-refresh; custom JS implementations fight native scroll momentum and rubber-banding.
- **Valid Web Exception:** Installed standalone PWAs (`display-mode: standalone`) or feed-only app shells where native reload is disabled via `overscroll-behavior-y: contain` and you fetch fresh JSON data without a full document reload.
- Provide a visible refresh button / shortcut on desktop since mouse/trackpad users do not pull-to-refresh.

---

## 8. Optimistic Updates (Tier 2)

Update the UI immediately on click/submit (`<50ms`, obeying **Doherty Threshold**), send the network request in the background, and reconcile or roll back cleanly on failure.

- **Ideal For:** Likes, bookmarks, toggling checkboxes, reordering lists, archiving messages, renaming items, adding to cart.
- **FORBIDDEN For:** Irreversible destructive actions (Delete Organization), financial transfers/payments, security/permission changes, or actions with complex server-calculated pricing/inventory where faking success misleads the user.
- **Mandatory Failure Contract:** Always snapshot previous state, roll back cleanly on error, preserve user input (never wipe a failed comment draft!), and surface a clear retry action.

```tsx
import { useOptimistic, startTransition } from 'react';

function LikeButton({ liked, count, onToggle }: Props) {
  const [optimistic, setOptimistic] = useOptimistic(
    { liked, count },
    (state, nextLiked: boolean) => ({
      liked: nextLiked,
      count: state.count + (nextLiked ? 1 : -1),
    })
  );

  const handleClick = () => {
    const next = !optimistic.liked;
    startTransition(async () => {
      setOptimistic(next);
      await onToggle(next); // Auto-reverts if parent state does not commit
    });
  };

  return (
    <button onClick={handleClick} aria-pressed={optimistic.liked} className="tabular-nums">
      {optimistic.liked ? '♥' : '♡'} {optimistic.count}
    </button>
  );
}
```
- **Alternative:** TanStack Query `useMutation` (`onMutate` cancel + snapshot + optimistic cache update, `onError` restore snapshot, `onSettled` invalidate).

---

## 9. Responsive Dialog & Destructive Confirmation Pattern (Tier 1)

- **Responsive Pairing:** Use a centered accessible Dialog on desktop (`>=768px`) and swap to a **Bottom Sheet** on mobile viewports for non-destructive forms/pickers.
- **High-Stakes / Catastrophic Actions (e.g., Delete Organization):** Use an accessible Dialog (`@base-ui/react`, `radix-ui`, `reka-ui`, `bits-ui`, or `<dialog>`) with focus trap, `Esc` dismiss, focus restoration, explicit blast-radius summary, and **type-to-confirm** (never auto-focus the destructive confirm button).
