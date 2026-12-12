# Mobile Micro-Interactions & Haptics Choreography

Mobile micro-interactions pair **120Hz visual motion** with **restrained tactile haptics**. If an interaction is visual-only when physical resistance or a snap point occurred, it feels flat; if every tap vibrates heavily, it feels obnoxious.

## Haptics Choreography Table

| Interaction Moment | React Native (`expo-haptics`) | Flutter (`HapticFeedback`) | SwiftUI (`.sensoryFeedback`) |
| :--- | :--- | :--- | :--- |
| **Detent / Picker / Slider tick** | `selectionAsync()` | `selectionClick()` | `.selection` |
| **Toggle / Like / Add to cart** | `impactAsync(Light)` | `lightImpact()` | `.impact(weight: .light)` |
| **Sheet snap / Swipe threshold** | `impactAsync(Medium)` | `mediumImpact()` | `.impact(weight: .medium)` |
| **Hold-to-confirm complete / Peak** | `notificationAsync(Success)` | `heavyImpact()` | `.success` |
| **Validation error / Limit hit** | `notificationAsync(Error)` | `vibrate()` | `.error` |
| **Warning / Destructive swipe** | `notificationAsync(Warning)` | `mediumImpact()` | `.warning` |

*Reanimated tip:* Trigger `expo-haptics` from a UI-thread gesture worklet via `runOnJS(triggerHaptic)()` ONLY on threshold crossings (track a `hasTriggered` shared boolean so it never fires 120 times per second!).
*Flutter note:* Core `HapticFeedback` does not expose iOS `UINotificationFeedbackGenerator` (`success`/`warning`/`error`); use the closest built-in impacts above, or add a lightweight wrapper (`haptic_feedback` / `gaimon`) when exact semantic notification pulses matter.

---

## 01. Animated Theme Switching (Tier 3)

- **RN/Expo:** Capture screen snapshot + animate circular clip reveal in `@shopify/react-native-skia`, OR perform a clean `200ms` crossfade when switching color schemes.
- **Flutter:** `AnimatedTheme(duration: 220.ms)` or `animated_theme_switcher` circular reveal shader.
- **SwiftUI:** Prefer system `.preferredColorScheme` crossfade; avoid heavy custom overlays that break native navigation bar transitions.
- **Reduce Motion:** Switch palette immediately with zero reveal mask.

---

## 02. Connected Progress Indicators (Tier 2)

Drive progress pills, onboarding dots, and step connector lines continuously—animating line fill smoothly from a completed node into the next (`fill -> next node · 220ms`) or interpolating directly from scroll/gesture offset (`interpolate(scrollX, ...)` in Reanimated, `ScrollController` / `TabController.animation` in Flutter, `.scrollTransition` / `matchedGeometryEffect` in SwiftUI) rather than snapping abruptly after scroll ends.

---

## 03. Skeleton Screens & Skeleton-to-Content Transition (Tier 2)

- **Grace Window:** Wait `150–250ms` before showing skeletons so cached local reads render straight to content with zero flicker.
- **Exact Geometry Lock:** Match real card height, image `aspectRatio`, and text line metrics (`0pt` layout shift).
- **Platform Picks:**
  - **Flutter:** `skeletonizer` wraps your actual widget tree directly so layout never drifts from real content!
  - **SwiftUI:** `.redacted(reason: isLoading ? .placeholder : [])` + `.animation(.easeOut(duration: 0.2), value: isLoading)` + subtle shimmer (disabled under Reduce Motion).
  - **RN/Expo:** Reanimated opacity pulse (`0.4 -> 0.85`) or Skia/LinearGradient shimmer with `FadeIn.duration(200)` on live content mount.

---

## 04. Real-Time Input Feedback (Tier 2)

- **Reward Early, Punish Late:** Update live password strength meters (`Weak -> Fair -> Good -> Strong`) and rule checklists (`12+ chars`, `number`, `symbol`) **on every keystroke** so users see requirements met immediately; wait for blur/submit before showing red validation errors on open fields, and clear errors the instant input becomes valid.
- **Tactile Error Cue:** Pair inline red error copy with a short horizontal shake (`±6pt`, `260ms`, disabled under Reduce Motion) + `.error` haptic (`notificationAsync(Error)`).
- **Keyboard Polish:** Set exact keyboard types (`email-address`, `decimal-pad`, `oneTimeCode` for SMS autofill) and `returnKeyType` (`next` / `done`) to move focus smoothly between fields.

---

## 05. Elastic Overscroll (Tier 2)

- Preserve native platform overscroll physics (`BouncingScrollPhysics` on iOS, Material 3 `StretchingOverscrollIndicator` on Android) rather than disabling bounce arbitrarily.
- **Stretchy Hero Headers:** Scale top product/profile hero image smoothly (`scale: 1 -> 1.35`) when `scrollY < 0` on the UI thread (`useAnimatedScrollHandler` / SwiftUI `onScrollGeometryChange` / Flutter `SliverAppBar(stretch: true)`).

---

## 06. Swipe-to-Action (Tier 2 — Mobile Staple)

Reveal contextual actions progressively as the finger drags (`drag · reveal · snap`) instead of popping the action button in all at once; on commit, smoothly collapse row height so remaining rows slide up cleanly.

- **RN/Expo:** Use **`ReanimatedSwipeable`** from `react-native-gesture-handler` (UI-thread Reanimated replacement for legacy `Swipeable`).
- **Flutter:** `flutter_slidable` (custom action panes, motion presets, confirm/dismiss).
- **SwiftUI:** Native `.swipeActions(edge: .trailing, allowsFullSwipe: true)`.
- **Mandatory Ergonomics & Ethics:**
  1. Fire `.warning` / `mediumImpact` haptic exactly once when crossing full-swipe threshold.
  2. Never block routine remove/archive with an alert dialog—execute immediately with a **4–5s Undo snackbar/toast** positioned above the bottom tab bar.
  3. Always provide accessible equivalents (`accessibilityActions` in RN, `Semantics(customSemanticsActions: ...)` in Flutter, native `.swipeActions` in SwiftUI).

---

## 07. Hold-to-Confirm (Tier 3)

Press-and-hold (`hold 1.2 s · early release cancels`, `900–1200ms`) with a left-to-right or radial progress fill, live countdown (`1.2 s -> 0.7 s`), and escalating light haptic ticks (`every 200ms`), finishing with `.success` haptic—ideal for irreversible one-tap risks (deleting a project/item, confirming a trade, stopping a live broadcast, emergency SOS).

- **Skip for Catastrophic Account Deletion:** Use a standard confirmation sheet listing impact + explicit confirmation button/text.
- **Mandatory Accessibility:** Expose a standard VoiceOver/TalkBack double-tap custom action (or confirmation fallback) because assistive-tech users cannot reliably perform timed long-presses.

---

## 08. Selection-Aware Floating Toolbar (Tier 2)

When the user selects text or enters multi-select mode in a gallery, inbox, or list, spring-reveal a compact floating pill bar anchored cleanly to selection bounds (or docked above the bottom safe area / soft keyboard).

- Include tabular selected count (`"3 selected"`), max 3–4 high-priority icon+label actions (`>=44pt` targets), and a crisp `"Cancel"` / `"Done"` exit.

---

## 09. Particle Burst Feedback (Tier 3 — Milestones Only)

Short decorative ring of micro-sparks (`decorative · fades in 350 ms`, `<25` particles) radiating cleanly from a completed checkbox or milestone CTA.

- **Implementations:** `@shopify/react-native-skia` particle canvas (RN), `rive` state machine or `confetti` (Flutter), SwiftUI `Canvas` + `TimelineView` (iOS).
- **Guardrails:** Reserve for Peak-End milestones (checkout success, streak hit, task/goal completion in consumer apps). Keep `<25` particles, zero layout interference, and skip completely when Reduce Motion is enabled.

---

## 10. Multi-Selection Stacking (Tier 3)

When dragging multiple selected thumbnails/files toward an Archive/Album target, gather the actual item previews into a **fanned, layered visual stack** (`rotation: -4° / 0° / +4°`) with a top-right rolling count badge (`3`) instead of a plain `"3 files"` text pill. Keep standard checkmarks + bottom floating bar for dense text lists.

---

## 11. Animated Empty-State Transition (Tier 2)

Sequence the final item exit into the empty state (`collapse 200 ms -> rise 220 ms`): check off / dismiss the last row, smoothly collapse its height (`200ms`), then gently rise + fade the empty-state icon, concise copy, and **one thumb-zone primary CTA** into place (`220ms`). Reverse smoothly when the first item enters.
