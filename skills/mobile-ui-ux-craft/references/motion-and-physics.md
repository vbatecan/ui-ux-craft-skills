# Mobile Motion Physics, Principles & 120Hz Transitions

Mobile users touch pixels directly. Any frame drop, non-interruptible freeze, or velocity discontinuity immediately feels cheap.

### UI-Thread & Spring Calibration Baseline
- **Never animate on JS thread** (no RN `Animated` with `useNativeDriver: false` on hot gestures; no animating `width`/`height`/`margin` directly in RN worklets when `transform` works).
- **Preferred Springs:**
  - **Snappy UI control (toggle, badge, sheet snap):** SwiftUI `.snappy` (`duration: 0.3, bounce: 0.05`) / Reanimated `withSpring(v, { damping: 28, stiffness: 360, mass: 0.9 })` / Flutter `SpringDescription(mass: 1, stiffness: 380, damping: 30)`.
  - **Playful / consumer emphasis:** SwiftUI `.bouncy` / Reanimated `{ damping: 18, stiffness: 280 }`.
- **Reduce Motion Gate (Mandatory):**
  - **RN:** `useReducedMotion()` from `react-native-reanimated` (or `AccessibilityInfo.isReduceMotionEnabled()`).
  - **Flutter:** `MediaQuery.disableAnimationsOf(context)`.
  - **SwiftUI:** `@Environment(\.accessibilityReduceMotion) var reduceMotion`.

---

## 1. Interruptible Motion (Tier 1)

Users constantly grab a closing sheet, swipe back halfway and cancel, or tap rapidly.

- **How it works:** Physics-based springs inherit the **current instantaneous velocity** whenever the target changes mid-flight—zero snapping, zero frozen inputs.
- **Implementations:**
  - **SwiftUI:** State-driven `.animation(.snappy, value: state)` is interruptible by default.
  - **RN/Expo:** Reanimated `withSpring(target, { velocity: event.velocityY, damping: 28, stiffness: 320 })` inside `Gesture.Pan()` (`onBegin` cancels running animations seamlessly).
  - **Flutter:** `AnimationController.animateWith(SpringSimulation(spring, current, target, velocity))`.

---

## 2. Origin Awareness (Tier 2)

Menus, detail screens, and context sheets must expand out of the tapped card/button coordinates—not slide arbitrarily from off-screen when a direct spatial relationship exists.

- **SwiftUI:** `.matchedTransitionSource(id: item.id, in: ns)` on the tapped card.
- **Flutter:** `Hero(tag: item.id, ...)` or Material `OpenContainer` (`animations` package).
- **RN/Expo:** Measure trigger bounds (`measureInWindow`) or Reanimated shared/layout transitions so popovers/sheets anchor to the press rect.

---

## 3. Shared Element / Zoom Transition (Tier 2)

Preserves spatial context between a feed card and its detail screen or media viewer.

- **SwiftUI (iOS 18+ Gold Standard):**
  ```swift
  // Source card
  ProductCard(item: item)
      .matchedTransitionSource(id: item.id, in: namespace)

  // Destination view
  ProductDetailView(item: item)
      .navigationTransition(.zoom(sourceID: item.id, in: namespace))
  ```
  *(Supports interactive swipe-to-dismiss back into the source tile automatically!)*
- **Flutter:** `Hero(tag: ...)` for image/card morphs or `OpenContainer` for Material container transforms.
- **RN/Expo:** Prefer reliable origin-aware scale + opacity modal transitions (`measureInWindow` + Reanimated `withSpring`) on Fabric; `sharedTransitionTag` remains version-dependent across Reanimated 4 / `react-native-screens` releases—verify before shipping.

---

## 4. Morph (Tier 2)

Transform a button in-place (`"Pay $48"` -> compact spinner -> `"Confirmed ✓"` + success haptic) without layout jumps or redundant loading dialogs.

- **SwiftUI:** `.contentTransition(.symbolEffect(.replace))` + `.animation(.snappy, value: phase)`.
- **Flutter:** `AnimatedSize` / `AnimatedSwitcher` with `ScaleTransition` + `FadeTransition`.
- **RN/Expo:** Reanimated `LinearTransition.springify()` on button container + `FadeIn`/`FadeOut` icons.

---

## 5. Rolling Numbers (Tier 3)

Roll only changed digits vertically while locking widths with tabular numerals.

- **SwiftUI:** Built-in, zero dependencies:
  ```swift
  Text(subtotal, format: .currency(code: "USD"))
      .monospacedDigit()
      .contentTransition(.numericText(value: subtotal))
      .animation(.snappy, value: subtotal)
  ```
- **RN/Expo & Flutter:** Animate individual digit slots via Reanimated masked translateY or Flutter `AnimatedSlide`/`TweenAnimationBuilder` (or `animated_flip_counter`).
- **Frequency Guidance:** Discrete state changes (cart totals, price toggles) roll cleanly. `1Hz` countdown timers may roll softly when featured as a calm focal pill (gated by Reduce Motion), but stay static tabular numerals in dense feeds. Always skip rolling at `>3Hz` telemetry where motion blurs legibility.

---

## 6. Staggering (Tier 3 — Strict Mobile Budget)

- **Hard Budget:** `20–35ms` per item, **cap total stagger at `<=250ms`**, and animate **only initial viewport items** (`index < 6`).
- **Skip when:** Virtualized cells recycling during fast scrolling (staggering recycled rows feels broken and sluggish!), back navigation, or pull-to-refresh updates.

---

## 7. Scroll Snap & Axis Disambiguation (Tier 2)

Horizontal carousels inside vertical feeds MUST snap cleanly onto whole cards (peeking `12–16pt` of the next card to afford scrolling) without stealing vertical scroll gestures.

- **SwiftUI:**
  ```swift
  ScrollView(.horizontal, showsIndicators: false) {
      LazyHStack(spacing: 12) {
          ForEach(items) { item in CardView(item) }
      }
      .scrollTargetLayout()
  }
  .scrollTargetBehavior(.viewAligned)
  .contentMargins(.horizontal, 16, for: .scrollContent)
  ```
- **RN/Expo:** `FlatList`/`FlashList` with `snapToInterval={cardWidth + gap}`, `decelerationRate="fast"`, `disableIntervalMomentum`, and `Gesture.Pan().activeOffsetX([-10, 10]).failOffsetY([-10, 10])` for custom horizontal gestures inside vertical feeds.
- **Flutter:** `PageView(controller: PageController(viewportFraction: 0.88))` or custom `ScrollPhysics` snap.

---

## 8. Rubber Banding (Tier 2)

Elastic resistance when dragging past scroll or sheet limits.

- **Flutter:** `BouncingScrollPhysics()` (native iOS bounce) or `ClampingScrollPhysics()` + Material 3 `StretchingOverscrollIndicator` on Android.
- **SwiftUI:** Native `ScrollView` bounces by default; apply hyperbolic damping in custom `DragGesture`s.
- **RN/Expo:** Use the rubber-band clamp inside a Reanimated UI-thread worklet:
  ```ts
  'worklet';
  const rubberBand = (offset: number, dim: number, c = 0.55) => {
    const abs = Math.abs(offset);
    return Math.sign(offset) * ((abs * c * dim) / (dim + c * abs));
  };
  ```

---

## 9. Fling (Tier 2)

Dismiss sheets, lightboxes, and swipe cards based on **release velocity** as well as distance:
```ts
'worklet';
const shouldDismiss =
  e.translationY > sheetHeight * 0.35 || (e.translationY > 20 && e.velocityY > 500);
```
Always seed your exit/return spring with `e.velocityY` so the animation seamlessly inherits finger momentum.

---

## 10. Anticipation, Squash & Stretch, and Exaggeration (Tier 3)

- **Anticipation:** Express as immediate tactile press compression (`scale: 0.96–0.97` on touch-down in `<60ms`, springing back on release). Never delay tap execution for a wind-up!
- **Squash & Stretch:** Subtle volume-preserving deformation (`scaleX: 1.05, scaleY: 0.95`) suited to consumer/social/gaming apps (like buttons, toggles, floating badges)—omit in banking, health, or enterprise mobile tools.
- **Exaggeration:** Reserve bold spring bounce or scale pop for **Peak-End milestones** (`<5%` of taps: order confirmed, goal completed, streak unlocked).
