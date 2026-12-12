# Mobile Visual Systems: Geometry, Spacing, Depth & Color

## 1. Concentric Border Radius (Tier 1)

Modern phones have deeply rounded display corners (~`39–55pt` radius) and nested card/sheet surfaces. Non-concentric corners look jarring on handheld hardware.

**Formula:**
```text
R_inner = max(0, R_outer - padding)
```
- **Nested Cards / Buttons inside Sheets:** If a bottom sheet has `R_outer = 28pt` and `padding = 16pt`, inset CTAs/cards at `R_inner = 12pt`.
- **Full-Width Edge Elements:** Match hardware screen concentricity when elements sit near display corners.

### Cross-Platform Implementation
- **SwiftUI (iOS):** Prefer **`ConcentricRectangle`** (iOS 26+ for hardware/container-aware concentric corners) or **`ContainerRelativeShape`** (iOS 14+ inside widgets/containers with `.containerShape(...)`), falling back to `RoundedRectangle(cornerRadius: max(0, outer - pad), style: .continuous)` (continuous squircle corners!).
- **React Native / Expo:** Compute `borderRadius: Math.max(0, outerRadius - padding)` and set `borderCurve: 'continuous'` (iOS squircle curve supported in RN New Architecture).
- **Flutter:** Compute `BorderRadius.circular(math.max(0, outerRadius - padding))` or use `RoundedSuperellipseBorder` / `ContinuousRectangleBorder` for Apple-like smooth corners.

---

## 2. 4-Point / 4dp Spacing Grid (Tier 1)

Use `4pt` (iOS) / `4dp` (Android) as the atomic unit, with `16pt` standard horizontal screen margins (`20pt` on larger phones/tablets).

| Token | Value | Mobile Usage |
| :--- | :--- | :--- |
| `4pt/dp` | Tight | Badge-to-icon offset, micro hairline gap |
| `8pt/dp` | Compact | Icon-to-label gap, chip spacing, stacked metadata lines |
| `12pt/dp` | Control | List tile internal padding, segmented control inset |
| `16pt/dp` | Standard | Screen horizontal gutter, card padding, form row gaps |
| `24pt/dp` | Section | Separation between distinct card groups / settings sections |
| `32pt/dp` | Macro | Hero-to-content spacing, sheet header clearance |

---

## 3. Three-Layer Depth Architecture (Tier 1)

Keep mobile screens optically calm within **3 depth tiers**:

1. **Layer 0 — Base Canvas:** Grouped system background (`systemGroupedBackground` on iOS, `surface` on Material 3).
2. **Layer 1 — Content Surfaces:** Cards, grouped inset list rows, media tiles.
3. **Layer 2 — Elevated Overlays:** Bottom sheets, floating action bars, toasts, alerts, popovers.

---

## 4. Surface Elevation: iOS vs. Material 3 (Tier 1)

Respect platform-native depth cues rather than forcing heavy web drop shadows onto mobile:

- **iOS (Light & Dark):**
  - Light mode: Subtle grouped background contrast (`#F2F2F7` canvas -> `#FFFFFF` card) + ultra-soft shadow only on floating bars/sheets.
  - Dark mode: **Luminance elevation** (`#000000` base -> `#1C1C1E` elevated -> `#2C2C2E` overlay) + translucent blur materials (`.regularMaterial` / `.ultraThinMaterial` / `expo-blur`) + subtle `0.5pt` hairline border (`rgba(255,255,255,0.10)`).
- **Android / Material 3 (Flutter & RN Android):**
  - Use **Tonal Surface Elevation** (`surfaceContainerLowest` -> `surfaceContainerLow` -> `surfaceContainer` -> `surfaceContainerHigh` -> `surfaceContainerHighest`) rather than relying solely on harsh black `elevation` shadows, especially in dark mode.
  - Note: Android `elevation` clips shadows differently than iOS `shadowOffset`/`shadowOpacity`; keep shadows subtle and prefer tonal stepping + `1dp` outlineVariant borders for crisp cross-platform parity.

---

## 5. 60:30:10 Color Rule (Tier 1)

- **60% Neutral Canvas & Surfaces:** Reduces glare on OLED/high-brightness mobile displays.
- **30% Secondary Chrome:** Tab bar container, input fills, secondary chips, borders, muted labels.
- **10% Accent / Primary Action:** Primary CTA button, active tab icon/label, selected toggle, semantic alerts.

**OLED Dark Mode Tip:** Pure `#000000` is fine for Layer 0 on iOS OLED screens, but avoid pairing pure `#000000` with pure `#FFFFFF` body text (causes halation/smearing on OLED scroll)—use off-white primary text (~`93–96%` lightness) and charcoal elevated surfaces (`#161618` / `#1C1C1E`).

---

## 6. OKLCH -> Wide-Gamut Display P3 & Material HCT (Tier 1)

Design your semantic palette in **OKLCH** for perceptually equal lightness across hues (so green success, red danger, and blue brand accents carry balanced visual weight), then map to native color spaces:

- **SwiftUI (iOS):** Native Display P3 support (`Color(.displayP3, red: ..., green: ..., blue: ...)` or Asset Catalog wide-gamut colors with automatic sRGB fallback).
- **Flutter (Material 3):** **HCT (Hue, Chroma, Tone)** via `ColorScheme.fromSeed(seedColor: ..., brightness: ...)` provides perceptually uniform tonal palettes out of the box, guaranteeing accessible `onSurface` / `onPrimaryContainer` pairings.
- **React Native / Expo:** Store OKLCH-derived semantic hex/P3 tokens in a theme dictionary (`PlatformColor` for native iOS/Android system semantic colors when matching OS chrome).
