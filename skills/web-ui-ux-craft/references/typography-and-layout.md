# Web Typography, Readability & Layout Stability

## 1. Tabular Numbers (Tier 1)

Proportional digits have uneven advance widths (`1` is narrower than `8`), causing horizontal jitter whenever live numbers tick, and ragged decimal alignment in tables.

**Use on:** Data tables, invoice amounts, prices, countdowns, timers, dashboards, badge counts, pagination numbers, rolling counters.
**Skip on:** Static body prose where proportional numerals read more naturally.

```css
.numeric {
  font-variant-numeric: tabular-nums;
  /* Tailwind: class="tabular-nums" */
}
```

---

## 2. Widows & Line Wrapping (Tier 2)

A **widow** (or trailing orphan word) is a lonely short word sitting alone on the last line of a heading or paragraph.

- **Headings, hero titles, card titles, modal prompts (`<=4–6 lines`):** `text-wrap: balance;` evenly distributes words across lines.
- **Body paragraphs & descriptions:** `text-wrap: pretty;` avoids single-word trailing lines without forcing overly narrow early lines.

```css
h1, h2, h3, .card-title {
  text-wrap: balance;
}

p, .description {
  text-wrap: pretty;
}
```

**Caveats:**
- `text-wrap: balance` has browser line-count caps (~6 lines in Chromium) and extra layout cost—never put it on long articles or massive virtualized tables.
- Both properties degrade cleanly to standard wrapping in older browsers.

---

## 3. Truncation (Tier 1)

Unbounded user-generated strings break cards, nav items, and table columns. Choose the truncation mode that preserves identifying information:

| Mode | CSS / Pattern | Best For |
| :--- | :--- | :--- |
| **Single-line end** | `overflow: hidden; text-overflow: ellipsis; white-space: nowrap;` (Tailwind: `truncate`) + `min-w-0` on flex parent! | Nav labels, sidebar items, short table cells. |
| **Multi-line clamp** | `display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;` (`line-clamp-2`) | Card excerpts, product titles, comments. |
| **Middle truncation** | Split string in JS (`prefix…suffix`, keeping file extension or last 4–6 chars) | Filenames (`quarterly-report-…final.pdf`), wallet addresses, git SHAs, URLs. |

**Mandatory Rules:**
- Inside flex containers, set `min-w-0` on the flex child or `truncate` will silently fail to shrink.
- Never truncate destructive confirmations, prices, error messages, or primary CTAs.
- Provide full-text access via tooltip/title, expandable row, or detail drawer when truncated data is decision-critical.

---

## 4. x-Height & Font Fallback Metrics (Tier 1)

**x-height** is the height of lowercase letters (`x`) relative to uppercase (`H`). Two fonts at `14px` can look radically different in size and legibility.

- **UI / Dense Interfaces / Small Labels (`11–14px`):** Choose sans-serif fonts with generous x-height (e.g., Inter, Geist, SF Pro, Plus Jakarta Sans, IBM Plex Sans, Roboto).
- **Prevent Font-Swap Layout Shift:** Match your fallback font's x-height to your webfont using `font-size-adjust` or framework metric overrides (`next/font` `adjustFontFallback: true`, `@font-face` `size-adjust` / `ascent-override`).

```css
body {
  font-family: "Inter", system-ui, -apple-system, sans-serif;
  font-size-adjust: from-font; /* Keeps fallback lowercase height matched */
}
```

---

## 5. Ligatures (Tier 3)

**Ligatures** fuse colliding character pairs (`fi`, `fl`) or code operators (`=>`, `!==`, `->`) into a single cleaner glyph.

- **Enable (`common-ligatures contextual`):** Editorial copy, headings with serif/humanist display fonts, code blocks/editors using JetBrains Mono or Fira Code (if user/brand prefers).
- **Disable (`font-variant-ligatures: none`):** Wide letter-spaced uppercase (`tracking-widest`), strict technical IDs/serial codes/inputs where fused characters obscure individual symbols, or documentation where readers must copy exact ASCII operators (`!=` vs `≠`).

---

## 6. Drop Caps (Tier 3 — Editorial Only)

Sizing up the opening letter of an article (`::first-letter` or modern CSS `initial-letter`) creates magazine-style entry rhythm.

- **Use ONLY when:** Long-form editorial essays, journalism, storytelling blogs, or literary landing sections with generous line length (`60–75ch`).
- **NEVER use when:** SaaS dashboards, cards, tables, modals, settings pages, or cramped mobile screens.

```css
article.editorial > p:first-of-type::first-letter {
  initial-letter: 3; /* Spans 3 lines in supporting browsers */
  font-weight: 700;
  margin-inline-end: 0.5rem;
}
```

---

## 7. Layout Shift (CLS) Prevention (Tier 1)

Cumulative Layout Shift causes rage misclicks (tapping an ad or "Delete" right as an element above finishes loading). Target **CLS < 0.05** (Google Good threshold is `<0.1`).

**Prevention Checklist:**
1. **Reserve media space upfront:** Always set explicit `width`/`height` attributes or CSS `aspect-ratio` on images, videos, embeds, and iframes.
2. **Match skeleton dimensions to loaded content:** Lock line heights, avatar sizes, and container heights so skeleton-to-content swap moves `0px`.
3. **Reserve dynamic chrome:** Never inject toast/promo banners into normal document flow above existing content—overlay them (`position: fixed`) or reserve fixed header space.
4. **Prevent scrollbar width jump:** Apply `scrollbar-gutter: stable;` on scrollable containers or `html` when dialogs/routes toggle overflow.
5. **Load fonts cleanly:** Preload critical variable fonts + `font-display: swap` (or `optional`) with metric-matched fallbacks.
6. **Animate transforms only:** Never reveal banners or accordions by pushing unrelated sibling content unexpectedly without user initiation.

---

## 8. Safe Areas & Mobile Browser Viewports (Tier 1)

Modern phones have notches, Dynamic Islands, curved corners, and bottom home indicators; mobile browsers also dynamically resize their URL/toolbars.

1. **Viewport meta tag:** Include `viewport-fit=cover` in `<meta name="viewport">`:
   ```html
   <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
   ```
2. **Inset padding on fixed bars, sheets, and full-bleed headers:**
   ```css
   .bottom-tab-bar {
     padding-bottom: max(0.75rem, env(safe-area-inset-bottom));
     padding-inline: max(1rem, env(safe-area-inset-left));
   }
   ```
3. **Dynamic viewport height:** Use `min-h-dvh` (`100dvh`) instead of `100vh` for full-screen layouts and drawers so bottom CTAs are not hidden behind iOS Safari / Android Chrome toolbars. Use `100svh` for hero heights that should never resize during scroll.
