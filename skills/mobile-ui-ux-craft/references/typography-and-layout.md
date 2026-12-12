# Mobile Typography, Readability, Safe Areas & Layout Stability

## 1. Tabular Numbers (Tier 1)

Eliminate horizontal jitter on live subtotals, flash-sale countdown timers, fitness metrics, OTP timers, and price tables.

- **React Native:**
  ```tsx
  <Text style={{ fontVariant: ['tabular-nums'] }}>$1,248.50</Text>
  ```
- **Flutter:**
  ```dart
  Text(
    '\$1,248.50',
    style: const TextStyle(fontFeatures: [FontFeature.tabularFigures()]),
  )
  ```
- **SwiftUI:**
  ```swift
  Text("$1,248.50").monospacedDigit()
  ```

---

## 2. Dynamic Type & Accessibility Font Scaling (Tier 1)

Mobile users frequently set OS text size to 130%–200%. Hard-coded fixed heights clip text and break layouts.

- **Rules:**
  - Never disable font scaling globally (`allowFontScaling={false}` in RN is an accessibility defect except on tiny icon-adjacent badges where an accessible label exists).
  - Use `minHeight` instead of fixed `height` on rows, cards, and buttons.
  - At large accessibility scales (`>=1.5x`), switch horizontal key-value rows (`Label   Value`) to vertical stacks (`ViewThatFits` / `DynamicTypeSize` in SwiftUI, `MediaQuery.textScalerOf(context)` in Flutter, `PixelRatio.getFontScale()` in RN).
  - **RTL & High Contrast:** Use logical directional edges (`leading`/`trailing`, `start`/`end`, `EdgeInsetsDirectional`) so swipes, carousels, and arrows mirror cleanly in RTL locales, and strengthen `1px` surface borders when High Contrast is active (`MediaQuery.highContrastOf(context)`, `@Environment(\.colorSchemeContrast)`).

---

## 3. x-Height, System Fonts, Ligatures & Drop Caps

- **x-Height (Tier 1):** System UI fonts (**SF Pro** on iOS, **Roboto** on Android) are optically engineered with generous x-height and optical size switching (`SF Pro Text` `<20pt`, `SF Pro Display` `>=20pt`). Prefer system fonts for utility apps; if loading a custom brand font (e.g., Inter, Plus Jakarta Sans), verify legibility at `12–13pt` captions.
- **Ligatures (Tier 3):** Keep default standard ligatures in prose, disable in OTP fields, license/tracking codes, and wide-tracked uppercase labels.
- **Drop Caps (Tier 3 — SKIP on Mobile by Default):** Narrow 375–430pt phone screens lack the horizontal line measure (`60–75ch`) needed for drop caps; they squeeze adjacent lines into ugly 2-word slivers. Omit drop caps on mobile except on iPad/tablet editorial layouts.

---

## 4. Truncation & Widows (Tier 1 / Tier 2)

- **Truncation:**
  - React Native: `numberOfLines={1} ellipsizeMode="tail"` (or `"middle"` for filenames, wallet addresses, and URLs!).
  - Flutter: `maxLines: 2, overflow: TextOverflow.ellipsis`.
  - SwiftUI: `.lineLimit(2).truncationMode(.tail)` (or `.middle` for paths/IDs).
  - Never truncate prices, primary CTA labels, or destructive warnings.
- **Widows (Tier 2):** Short mobile headlines look balanced when you join the final two short words with a non-breaking space (`\u00A0`) in static hero/empty-state strings, or avoid forcing awkward manual `\n` breaks that shatter under Dynamic Type scaling.

---

## 5. Layout Shift Prevention in Mobile Feeds (Tier 1)

Post-render jumps cause accidental taps on wrong cards or ads.

1. **Pre-size every media container:** Always declare explicit `aspectRatio` on images/videos before decode completes (pair with BlurHash/ThumbHash placeholders via `expo-image`, `cached_network_image`, or `AsyncImage`).
2. **Deterministic Virtualized Lists:**
   - **RN/Expo:** Use `@shopify/flash-list` with `getItemType` and accurate layout sizing (avoid unmeasured variable-height image cards popping open mid-scroll).
   - **Flutter:** Use `ListView.builder` / `SliverList` with `itemExtent` or `prototypeItem` when row heights are uniform.
   - **SwiftUI:** Use `LazyVStack` / `List` with fixed-ratio media frames.
3. **Skeleton Geometry Parity:** Loading skeletons must match exact card height and typography line metrics so swapping to live data produces `0pt` vertical jump.

---

## 6. Safe Areas, Edge-to-Edge & Soft Keyboard Avoidance (Tier 1)

Every screen must clear: **top status bar / Dynamic Island / camera cutout**, **bottom home indicator / Android 3-button or gesture bar**, **landscape side cutouts**, and the **soft keyboard**.

| Platform | Safe Area API | Keyboard Avoidance API |
| :--- | :--- | :--- |
| **React Native / Expo** | `react-native-safe-area-context` (`useSafeAreaInsets`, `SafeAreaView` with explicit `edges`) | `react-native-keyboard-controller` (frame-synced native animation across iOS & Android) over legacy `KeyboardAvoidingView` |
| **Flutter** | `SafeArea` widget or `MediaQuery.paddingOf(context)` (prefer `paddingOf` over full `MediaQuery.of` to avoid rebuilds) | `Scaffold(resizeToAvoidBottomInset: true)` + `MediaQuery.viewInsetsOf(context).bottom` for sticky bottom sheets/CTAs |
| **SwiftUI (iOS)** | Automatic safe area + `.safeAreaInset(edge: .bottom)` / `.safeAreaPadding()` (allows scrolling content to pass under translucent bars!) | Built-in `.safeAreaInset` + `@FocusState` + `.scrollDismissesKeyboard(.interactively)` |

**Edge-to-Edge Rule:** Let scroll content, backgrounds, and maps bleed behind top status bars and translucent bottom bars, while applying safe-area insets to interactive controls and readable content.
