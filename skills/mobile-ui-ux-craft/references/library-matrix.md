# Mobile UI/UX Library & Native API Matrix

## Native-First Decision Rule

On mobile, **platform-native primitives almost always beat JS/custom re-implementations** for scroll physics, safe areas, haptics, accessibility, and OS feel. Add a third-party library only when it runs natively/on the UI thread and solves a genuine cross-platform or multi-step gap.

---

## Multi-Platform Curated Matrix

| Capability | React Native / Expo (New Arch / Fabric) | Flutter (Material 3 / Cupertino) | Native iOS (SwiftUI / UIKit) |
| :--- | :--- | :--- | :--- |
| **Core Motion & Springs** | `react-native-reanimated` (v4 worklets) | Built-in `SpringSimulation`, `AnimationController`, `flutter_animate` | Built-in `.spring`, `.snappy`, `.bouncy`, `PhaseAnimator`, `KeyframeAnimator` |
| **Gestures (Pan / Pinch / Fling)** | `react-native-gesture-handler` (v2+ `Gesture.Pan/Pinch`) | Built-in `GestureDetector` / Gesture Arena | Built-in `DragGesture`, `MagnifyGesture`, `SpatialTapGesture` |
| **Bottom Sheets** | `@gorhom/bottom-sheet` (v5+) or `react-native-true-sheet` / Expo Router `formSheet` | `wolt_modal_sheet` (multi-page) or `showModalBottomSheet` | Native `.sheet` + `.presentationDetents` + `.presentationDragIndicator` |
| **Swipe-to-Action Rows** | `ReanimatedSwipeable` (`react-native-gesture-handler`) | `flutter_slidable` (or built-in `Dismissible`) | Native `.swipeActions` |
| **Virtualized Lists** | `@shopify/flash-list` | Built-in `ListView.builder` / `CustomScrollView` + `SliverList` | Built-in `List` / `LazyVStack` |
| **Shared Element / Zoom** | Origin-aware modal scale + fade (`measureInWindow` + Reanimated); `sharedTransitionTag` is version-dependent on Fabric | Built-in `Hero` + `animations` (`OpenContainer`) | `.matchedTransitionSource` + `.navigationTransition(.zoom)` (iOS 18+) |
| **Scroll Snap / Carousels** | `FlatList`/`FlashList` (`snapToInterval`, `decelerationRate="fast"`) | `PageView` / custom `ScrollPhysics` | `.scrollTargetLayout()` + `.scrollTargetBehavior(.viewAligned)` |
| **Overscroll Physics** | Native scroll bounce + Reanimated rubber-band worklet | `BouncingScrollPhysics` (iOS) / `StretchingOverscrollIndicator` (M3) | Native `ScrollView` bounce + `.onScrollGeometryChange` |
| **Haptics** | `expo-haptics` (called via `runOnJS` on threshold crossing) | Built-in `HapticFeedback` | Native `.sensoryFeedback` (iOS 17+) / `CoreHaptics` |
| **Skeleton Screens** | Reanimated shimmer / `moti` skeleton | `skeletonizer` (wraps real widget tree!) | Native `.redacted(reason: .placeholder)` |
| **Rolling Numbers** | Reanimated masked digit columns | `animated_flip_counter` / `TweenAnimationBuilder` | Built-in `.contentTransition(.numericText())` + `.monospacedDigit()` |
| **Tabular Numbers** | `fontVariant: ['tabular-nums']` | `FontFeature.tabularFigures()` | `.monospacedDigit()` |
| **Concentric Radius** | `Math.max(0, R - pad)` + `borderCurve: 'continuous'` | `ContinuousRectangleBorder` / `RoundedSuperellipseBorder` | `ConcentricRectangle` (iOS 26+) / `ContainerRelativeShape` / `.continuous` |
| **Safe Area & Keyboard** | `react-native-safe-area-context` + `react-native-keyboard-controller` | `SafeArea` / `MediaQuery.paddingOf` + `viewInsetsOf` | `.safeAreaInset` + `.safeAreaPadding` + `.scrollDismissesKeyboard(.interactively)` |
| **Pull to Refresh** | Native `RefreshControl` | `RefreshIndicator.adaptive` | Native `.refreshable { }` |
| **Images & Lightbox** | `expo-image` (BlurHash/ThumbHash) + Reanimated pinch/pan viewer | `cached_network_image` + `InteractiveViewer` / `photo_view` | `AsyncImage` / Nuke + zoom transition + pinch/drag viewer |
| **Particles & Rich Vector Motion** | `@shopify/react-native-skia` or `lottie-react-native` / `rive-react-native` | `rive` (state machines) or `confetti` / `CustomPainter` | SwiftUI `Canvas` + `TimelineView` / `CAEmitterLayer` / Rive |
| **Custom GPU Shaders (Flagship FX)** | `@shopify/react-native-skia` (`RuntimeEffect` / SkSL) | `FragmentProgram` / `FragmentShader` (GLSL on Impeller) | SwiftUI Metal Shaders (`.colorEffect`, `.distortionEffect`, `.layerEffect`) |
| **3D Product / AR Inspection** | `expo-gl` + `three` (lightweight only) or Rive/video fallback | `flutter_3d_controller` / Rive / keyframe video fallback | Native `RealityKit` / `SceneKit` / QuickLook AR |
| **Toasts / Undo Snackbars** | `burnt` (native iOS/Android toasts) or `sonner-native` | `ScaffoldMessenger.showSnackBar` / `toastification` | Custom overlay pill above `.safeAreaInset(edge: .bottom)` |
| **Offline-Safe Optimistic Data** | `@tanstack/react-query` (persisted) / Legend-State / WatermelonDB | Riverpod + Drift / Isar | SwiftData + optimistic actor store |

---

## Architecture & Compatibility Notes

1. **React Native Fabric / New Architecture:** Always verify gesture, sheet, and keyboard packages support Fabric + Reanimated 4 (avoid abandoned legacy `Swipeable` or bridge-only animation packages).
2. **Flutter Impeller:** Prefer vector `Canvas` / `rive` / `flutter_animate` over heavy shader compilation jank; use granular `MediaQuery.paddingOf(context)` / `MediaQuery.disableAnimationsOf(context)` instead of `MediaQuery.of(context)` so unrelated metric changes do not trigger full-tree rebuilds.
3. **SwiftUI OS Availability:** Gate iOS 18+ (`.navigationTransition(.zoom)`) and iOS 26+ (`ConcentricRectangle`) modifiers with `#available` helpers that degrade cleanly to `.sheet`/standard push and `RoundedRectangle(cornerRadius: ..., style: .continuous)` when targeting older iOS versions.
