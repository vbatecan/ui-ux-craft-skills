# Mobile Component Open & Close Choreography

Mobile controls live directly under touch gestures. Pair **Spatial vs. Effects spring separation** (Material 3 Expressive) with **Apple Fluid Interface** depth cues and threshold-gated haptics—always on the UI thread.

## Spatial vs. Effects Spring Calibration

- **Spatial Springs** (position, scale, corner radius, sheet height): Mild overshoot (`dampingRatio ~0.8`) for responsive physical weight.
- **Effects Springs** (opacity, backdrop scrim, blur, color): **Critically damped (`dampingRatio = 1.0`, zero overshoot)** so fades never flicker or overshoot.
- **Open vs. Close Asymmetry:** Closes run **25–35% faster** with zero bounce—when a user dismisses a menu or sheet, clear the screen immediately.

| Speed Tier | Scope | Material 3 Expressive Spatial | Material 3 Effects (No Overshoot) | SwiftUI Preset | Reanimated 4 Spring |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Fast** | Buttons, switches, checkboxes, chips, icon swaps | `damping: 0.6–0.8`, `stiffness: 800–1400` | `damping: 1.0`, `stiffness: 3800` | `.snappy(duration: 0.2)` | `{ damping: 26, stiffness: 500, mass: 0.8 }` |
| **Default** | Dropdowns, context menus, bottom sheets, toasts | `damping: 0.8`, `stiffness: 380` | `damping: 1.0`, `stiffness: 1600` | `.snappy` (`duration: 0.3`) | `{ damping: 28, stiffness: 360, mass: 0.9 }` |
| **Slow** | Full-screen zoom/hero transitions, modals | `damping: 0.8`, `stiffness: 200` | `damping: 1.0`, `stiffness: 800` | `.smooth(duration: 0.4)` | `{ damping: 30, stiffness: 220, mass: 1.0 }` |

---

## Mobile Component Open / Close Choreography Matrix

| Component | Open (Enter) | Close (Exit) | Platform APIs & Tactile Craft |
| :--- | :--- | :--- | :--- |
| **Buttons & Icon Swaps** | Touch-down `scale(0.96–0.97)` in `<60ms`; icon swap blur+scale or `.symbolEffect(.replace)` | Spring release to `1.0` (`140ms`) | SwiftUI `.contentTransition(.symbolEffect(.replace))`; RN Reanimated `withSpring`; Flutter `AnimatedScale` + `AnimatedSwitcher`. |
| **Menu / Drawer Toggle (`≡` <-> `×`)** | 2-stage collapse-then-rotate (`100ms + 110ms`) synced 1:1 with drawer drag progress | Reverse un-rotate -> spread bars (`100ms + 100ms`) | Drive bar progress directly from drawer `sharedValue` / `AnimationController` so dragging the drawer smoothly morphs the icon! |
| **Context Menus (Long-Press / `UIMenu`)** | Source element lifts (`scale 1 -> 1.04`) + soft shadow + backdrop vibrancy blur + origin-anchored spring menu + medium haptic | Menu retracts into origin; source settles cleanly back to `1.0` | SwiftUI native `.contextMenu`; RN `zeego` (native `UIMenu` / Android menu); Flutter `CupertinoContextMenu`. Fire `.selection` haptic when dragging across items. |
| **Dropdown / Popover Menus** | `scale(0.95->1)` + `opacity` from trigger anchor (`150–180ms` fast spatial + effects) | Fast `scale(1->0.97)` + `opacity` (`100–120ms`) | Never scale from `0`; on small screens with `>8` items, promote to a multi-detent **Bottom Sheet** instead. |
| **Bottom Sheets & Modals** | Slide from bottom edge with default spatial spring (`260–320ms`); backdrop scrim fades independently (effects spring); optional background page scale `1 -> 0.94` + top radius | 1:1 drag coupling + **fling velocity close** (`v > 500px/s` or `d > 35%`), inheriting finger velocity | SwiftUI `.sheet` + `.presentationDetents`; RN `@gorhom/bottom-sheet` v5 / `react-native-true-sheet`; Flutter `wolt_modal_sheet`. Medium impact on detent snap. |
| **Accordions & Expandable Rows** | Clip overflow + smooth spring height (`220–260ms`) + chevron `rotate(180deg)` | Faster collapse (`180ms`) + chevron `0deg` | SwiftUI `.animation(.snappy, value: isExpanded)`; Flutter `AnimatedSize` / `SizeTransition`; RN Reanimated `LinearTransition.springify()` (UI thread!). |
| **Tabs & Segmented Controls** | Sliding pill indicator (`matchedGeometryEffect` / Reanimated `withSpring` / `TabController.animation`) | Directional content slide matching index delta | Continuous interpolation during horizontal pager swipe feels far better than post-swipe snapping. |
| **Switches, Checkboxes & Radios** | Switch thumb widens slightly while finger holds before sliding; checkbox SVG/path `trim(from: 0, to: 1)` draw (`180ms`) | Crisp reverse spring (`120ms`) | Pair switch/checkbox commit with `.selection` / `lightImpact` haptic (`selectionAsync()` / `selectionClick()`). |
| **Toasts & Snackbars** | Edge slide above bottom tab bar (`bottom: tabBarHeight + safeAreaBottom + 12`) + stack depth scale (`1 - i * 0.05`) | Velocity swipe-to-dismiss along drag axis or `180ms` fade-out | `burnt` / `sonner-native` (RN), `ScaffoldMessenger` / `toastification` (Flutter), custom SwiftUI overlay above `.safeAreaInset(edge: .bottom)`. |
| **Search & Full-Screen Modals** | Origin-aware zoom (`.matchedTransitionSource` + `.navigationTransition(.zoom)`) or clean slide-up (`240–300ms`) | Interactive edge-swipe / vertical fling back into source frame | Focus search input seamlessly without fighting the sheet/modal entrance frame—coordinate with `react-native-keyboard-controller` or `@FocusState`. |

---

## Reduce Motion Degradation Rule

Under `useReducedMotion()` (RN), `MediaQuery.disableAnimationsOf(context)` (Flutter), or `@Environment(\.accessibilityReduceMotion)` (SwiftUI):
- Replace spatial zooms, 2-stage rotations, background sheet scaling, and directional slides with crisp **`<=150ms` opacity crossfades** (or instant state changes on high-frequency toggles).
- Keep functional state feedback (checkmarks, active tab indicator, subtle haptics) intact.

---

## Inline Reveal, Click-to-Edit & Sibling Reflow Choreography

Mobile screens are narrow and lose half their vertical viewport when the soft keyboard opens. Sudden inline form pops cause severe disorientation and push active inputs behind the keyboard.

### 1. Mobile Shift-Threshold Rule

- **`>=3` fields or tall multi-input edits** (e.g., billing address, complex item creation): **Do NOT expand inline.** Open a **Multi-Detent Bottom Sheet** or **Modal Form Sheet** with keyboard avoidance so the underlying document stays calm and scrollable.
- **`1–2` compact rows / short disclosure / single note field:** Keep inline with smooth UI-thread height + sibling reflow.

### 2. Platform Sibling-Reflow & Click-to-Edit Patterns

| Stack | Inline Height + Sibling Reflow | Key Craft Guardrail |
| :--- | :--- | :--- |
| **React Native / Expo (Reanimated 4)** | Apply `layout={LinearTransition.springify().damping(28).stiffness(360)}` on affected sibling containers + `entering={FadeIn.duration(160)}` / `exiting={FadeOut.duration(120)}` on the inline form. | Scope `LinearTransition` locally to the form/list container—never the screen root—to keep UI-thread layout passes cheap. |
| **Flutter (Impeller)** | Wrap expanding child in `ClipRect` + `AnimatedSize(duration: 240ms, reverseDuration: 180ms, curve: Curves.easeOutCubic)`. | Inside heavy `ListView` items, prefer `SizeTransition` with an explicit `AnimationController` over `AnimatedSize` to avoid continuous re-layout passes. |
| **Native iOS (SwiftUI)** | Mutate state in `withAnimation(.snappy(duration: 0.25))` with `.clipped()` and `.transition(.opacity.combined(with: .move(edge: .top)))`; use `.matchedGeometryEffect` for button-to-card morphs. | Pair inline text edits with identical font/padding (`Text` <-> `TextField` / `TextEditor`) so tapped text shifts `0pt`, revealing only a compact keyboard toolbar or `Cancel`/`Save` bar. |

### 3. Scroll-Anchor & Keyboard Stability
- When collapsing an upper section while opening a lower section, or when opening an inline field near the bottom fold, smoothly scroll the newly focused control into the safe zone above the soft keyboard (`ScrollViewReader.scrollTo`, Flutter `Scrollable.ensureVisible`, or `react-native-keyboard-controller` `KeyboardAwareScrollView`) instead of letting it jump away from the user's thumb.
