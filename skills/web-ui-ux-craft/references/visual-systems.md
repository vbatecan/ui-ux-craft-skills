# Web Visual Systems: Geometry, Spacing, Depth & Color

## 1. Concentric Border Radius (Tier 1)

Nested rounded containers look pinched or optically misaligned when parent and child share the same radius. Concentric corners share the same center point.

**Formula:**
```text
R_inner = max(0, R_outer - padding)
R_outer = R_inner + padding
```

- If `padding >= R_outer`, either increase `R_outer` (e.g., `rounded-3xl` `24px` with `p-4` `16px` -> `R_inner = 8px` `rounded-lg`) or tighten padding (`rounded-2xl` `16px` with `p-2` `8px` -> `R_inner = 8px`).
- **Rule of thumb:** Never let `R_inner` silently collapse to `0px` unless you intentionally want sharp inner dividers.

```css
.panel {
  --panel-radius: 20px;
  --panel-pad: 8px;
  border-radius: var(--panel-radius);
  padding: var(--panel-pad);
}

.panel-inner {
  border-radius: max(0px, calc(var(--panel-radius) - var(--panel-pad)));
}
```

**Skip when:** Full-bleed edge-to-edge inner dividers, inset hairline tables, or circular avatars (`9999px`) inside rectangular cards.

---

## 2. 4-Point Spacing Grid (Tier 1)

Anchor spacing, sizing, and radii to multiples of `4px` (`0.25rem`). Use `8px` increments for macro layout rhythm and allow `2px` only for optical alignment (e.g., nudging an icon to align with text baseline).

| Token | Value | Typical Usage |
| :--- | :--- | :--- |
| `space-1` | `4px` | Icon-to-badge tight gap, hairline offsets |
| `space-2` | `8px` | Inline icon-to-label gap, tight chip padding |
| `space-3` | `12px` | Compact control padding, dense list row gaps |
| `space-4` | `16px` | Standard card padding, form field spacing, mobile page gutter |
| `space-6` | `24px` | Card-to-card gaps, section sub-group separation |
| `space-8` | `32px` | Major layout region padding, modal spacing |
| `space-12`–`16` | `48–64px` | Marketing/editorial vertical rhythm |

**Law of Proximity:** Internal padding of a component MUST be smaller than or equal to the gap separating it from unrelated siblings (`gap_between_groups > gap_within_group`).

---

## 3. Three-Layer Depth Architecture (Tier 1)

Limit interface depth to **three clear semantic layers** so hierarchy reads instantly without visual mud:

1. **Layer 0 — Canvas (Recessed Background):** The base page or app shell behind all content. Lowest contrast/luminance in dark mode; softly tinted neutral in light mode.
2. **Layer 1 — Primary Surface (Cards, Panels, Sidebars):** Where content lives. Crisp separation from Layer 0 via surface step + hairline border.
3. **Layer 2 — Elevated / Floating Overlays (Modals, Popovers, Command Palettes, Tooltips, Sticky Bars):** Highest visual priority. Separated via stronger shadow/backdrop scrim + crisp border.

**Avoid:** Nesting 4+ cards inside cards with heavy borders and shadows—use subtle divider lines or whitespace grouping instead.

---

## 4. Surface Elevation: Light Mode vs. Dark Mode (Tier 1)

Light mode and dark mode obey opposite physics:

- **Light Mode:** Combine a brighter surface (`#fff` over soft `#f7f8fa` canvas), a subtle `1px` low-opacity border (`oklch(0% 0 0 / 0.08)`), and **multi-layered soft shadows** (a tight ambient shadow + a softer directional shadow).
- **Dark Mode:** Black drop shadows disappear against dark backgrounds. Express elevation by **stepping UP lightness** (`L + 4%` to `+7%` per layer) plus a delicate top/outer inner highlight (`inset 0 1px 0 oklch(100% 0 0 / 0.06)` and `1px solid oklch(100% 0 0 / 0.09)`).

```css
:root {
  --surface-0: oklch(97% 0.004 260);
  --surface-1: oklch(100% 0 0);
  --surface-2: oklch(100% 0 0);
  --border-subtle: oklch(20% 0.01 260 / 0.09);
  --shadow-1: 0 1px 2px oklch(0% 0 0 / 0.05), 0 4px 12px oklch(0% 0 0 / 0.04);
  --shadow-2: 0 4px 12px oklch(0% 0 0 / 0.08), 0 16px 36px oklch(0% 0 0 / 0.10);
}

.dark {
  --surface-0: oklch(14% 0.01 260);
  --surface-1: oklch(19% 0.012 260);
  --surface-2: oklch(24% 0.014 260);
  --border-subtle: oklch(100% 0 0 / 0.09);
  --highlight-top: inset 0 1px 0 oklch(100% 0 0 / 0.07);
  --shadow-1: var(--highlight-top), 0 1px 2px oklch(0% 0 0 / 0.35);
  --shadow-2: var(--highlight-top), 0 12px 32px oklch(0% 0 0 / 0.55);
}
```

---

## 5. 60:30:10 Color Rule (Tier 1)

Distribute visual area intentionally so accents carry real meaning (aligns directly with the **Von Restorff Effect**):

- **60% Dominant Neutral (Canvas & Primary Surfaces):** Low-chroma neutrals (`C <= 0.015` in OKLCH) that reduce eye fatigue.
- **30% Secondary Structure & Chrome:** Muted containers, sidebars, borders, secondary labels, subtle tinted pills.
- **10% Accent / Brand / Semantic Signals:** Primary CTA, active tab indicator, focus ring, status badges (success/warn/danger).

**Failure mode:** Applying the brand accent color to every card header, icon, border, and button destroys visual hierarchy. When everything is accented, nothing is accented.

---

## 6. OKLCH Color System (Tier 1)

HSL has broken perceptual brightness: `hsl(60 100% 50%)` (yellow) is dramatically brighter than `hsl(240 100% 50%)` (blue) at identical `L=50%`. **OKLCH (`oklch(L C H / alpha)`)** separates:
- **`L` (Lightness, `0%–100%`)**: Perceptually uniform—swapping hue `H` while holding `L` constant preserves contrast ratios reliably.
- **`C` (Chroma, `0–0.4`)**: Colorfulness/saturation. Keep neutral tints at `0.005–0.015`; interactive accents around `0.15–0.24`.
- **`H` (Hue, `0–360deg`)**: Color wheel angle.

### Practical OKLCH Pattern (Relative Color Tokens)
```css
:root {
  --accent: oklch(58% 0.21 255);
  --accent-hover: oklch(from var(--accent) calc(l - 0.05) c h);
  --accent-soft: oklch(from var(--accent) 95% 0.04 h);
  --danger: oklch(58% 0.22 25);   /* Same L=58% -> visually balanced with accent */
  --success: oklch(58% 0.16 150); /* Same L=58% -> uniform badge weight */
}
```

### Gamut & Contrast Guardrails
- Browsers automatically gamut-map out-of-sRGB OKLCH values onto the display, and wide-gamut displays (Display P3) render vivid chroma natively.
- For legacy PDF/canvas renderers or older embedded webviews, pair high-level tokens with sRGB hex fallbacks or let Tailwind v4 / Lightning CSS compile fallbacks automatically.
- Always verify foreground/background text contrast (`>=4.5:1` WCAG AA, or APCA `Lc >= 60` for body copy). In OKLCH, a lightness delta `|L_text - L_bg| >= 45%–50%` is a reliable starting heuristic before checking exact contrast.
