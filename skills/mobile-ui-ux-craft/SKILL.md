---
name: mobile-ui-ux-craft
description: >-
  Use when designing, building, polishing, or auditing mobile app UI/UX, touch
  ergonomics, gestures, bottom sheets, haptics, transitions, or micro-interactions
  in React Native, Expo, Flutter, or SwiftUI.
---

# Mobile UI/UX Craft

## Overview

Mobile interfaces live directly under the user's thumb at 60–120Hz. Great mobile UX combines native platform idioms (iOS HIG & Material 3), UI-thread physics, disciplined haptics, and strict situational restraint—adapting or omitting desktop web tropes that break on phones.

## Upfront Calibration (Before Writing Code)

1. **Codebase & OS-First Rule:** Respect existing app theme tokens, navigation architecture, and native OS idioms (iOS HIG / Material 3) before inventing new defaults.
2. **Pick 1 Mode + 3 Dials (`1–10`):**
   - **Mode:** `Operate` (utility/banking/chat) · `Persuade` (onboarding/showcase) · `Read` (articles/notes) · `Experience` (flagship/social).
   - **Dials:** `DESIGN_VARIANCE` (native predictability -> editorial expression), `MOTION_INTENSITY` (restrained -> flagship), `VISUAL_DENSITY` (spacious -> dense).
3. **Avoid Mobile AI Slop:** Never ship bubbly `rounded-2xl` web-card grids with blurry shadows, decorative circle icon badges on every row, web-style top navbars, or buzzword copy.

## Practicality Triage (Apply Before Coding)

| Tier | Rule | Practices |
| :--- | :--- | :--- |
| **Tier 1: Universal Defaults** | Apply on every screen unless platform-constrained. | 4pt/4dp Spacing, Concentric Border Radius (device bezel + nested cards), Three-Layer Depth, Surface Elevation (iOS materials / M3 tonal), 60:30:10 Color Rule, OKLCH -> Display P3 / HCT Tokens, Tabular Numbers, Layout Shift Prevention in Lists, Safe Area + Keyboard Avoidance, Truncation, x-height / System Fonts + Dynamic Type, Fitts's Law & Thumb Zone (`44pt`/`48dp` + `hitSlop`), Doherty Threshold (`<16ms` touch highlight, `<400ms` transitions), Von Restorff Effect, Interruptible UI-Thread Motion, Dark Pattern Refusal. |
| **Tier 2: Contextual Fit** | Apply when mobile navigation, feed, or gesture model calls for it. | Bottom Sheet (multi-detent), Pull to Refresh (native), Optimistic Updates + Offline Reconciliation, Mobile Combobox (searchable sheet), Lightbox (zoom + vertical fling), Skeleton Screens & Skeleton-to-Content Transition, Origin Awareness, Shared Element / Zoom Transition, Morph, Scroll Snap, Rubber Banding, Fling Velocity Dismissal, Connected Progress Indicators, Real-Time Input Feedback + Error Haptic, Elastic Overscroll, Swipe-to-Action (with Undo + accessible action), Selection-Aware Floating Bar, Animated Empty-State Transition, Change Blindness Cues, Honest Labour Illusion, Peak-End Rule. |
| **Tier 3: High Restraint / Rarely Mobile** | Use selectively for consumer/milestone/flagship polish or skip on phones. | Rolling Numbers (skip at `>3Hz` jitter), Staggering (viewport-only, cap `<250ms`), Anticipation (press scale only, zero artificial delay), Squash & Stretch (playful consumer apps only), Exaggeration (milestones only), Animated Theme Switching, Hold-to-Confirm (high-stakes + haptic ramp + VoiceOver/TalkBack action), Particle Burst (Skia/Rive milestones only), Multi-Selection Stacking (photo/card galleries), Command Palette (adapt as universal Spotlight/search sheet), Breadcrumbs (deep file browsers only), Hamburger Menu (secondary overflow only), Ligatures (code/editorial only), **Drop Cap (almost always SKIP on narrow mobile screens)**, Flagship Shader/Creative FX (grain dissolve, colour flood, brushstroke mask, 3D product flip, touch momentum — max 1 centerpiece, respect battery/thermals; degrade heavy 90k-particle/3D flythroughs to Rive/video). |

## Non-Negotiable Mobile Invariants

1. **UI-Thread Motion Only**: Never drive gestures or 60/120fps animations on the JS bridge. Use **Reanimated 4 worklets + Gesture Handler** (RN/Expo), **Impeller / `AnimationController` / `SpringSimulation`** (Flutter), or **SwiftUI `.spring` / CoreAnimation** (iOS).
2. **Thumb & Touch Ergonomics**: Enforce `>= 44×44pt` (iOS) / `>= 48×48dp` (Android) hit targets (use `hitSlop` / `contentShape` on smaller icons). Anchor primary frequent actions in the **bottom-third thumb zone**.
3. **Reduce Motion & Dynamic Type**: Always check `AccessibilityInfo.isReduceMotionEnabled` (RN), `MediaQuery.disableAnimationsOf(context)` (Flutter), or `@Environment(\.accessibilityReduceMotion)` (SwiftUI). Degrade spatial/particle effects to fast crossfades; never clip text when system font scale reaches 200%.
4. **Safe Areas & Soft Keyboards**: Respect Dynamic Island, notches, home indicator, Android edge-to-edge gesture bars, and soft keyboard insets on every sticky CTA, bottom sheet, and input screen.
5. **Restrained Haptics**: Pair haptics with physical thresholds (detent snap, swipe trigger, toggle, error, milestone)—never spam heavy impacts on every scroll tick or routine tap.
6. **Zero Mobile Dark Patterns**: Refuse cold-launch permission ambushes, fake/resetting countdown timers, hidden cancel buttons, dark paywalls, and fake loading delays.
7. **Verify Rendered Craft**: Run `python3 scripts/slop-scan.py <target>` for deterministic smell checks, then inspect rendered simulator/emulator screens (light + dark, keyboard open, large text scale) before signing off.

## Quick Reference (Load Only What You Need)

| Domain | Reference | Key Topics Covered |
| :--- | :--- | :--- |
| **Anti-Slop & Verification** | [references/anti-slop-playbook.md](./references/anti-slop-playbook.md) | Mobile AI-slop smells, copy/data authenticity, Mode + 3-Dial calibration, `Native-ize`/`De-Cardify`/`Distill` lenses, deterministic scan + simulator check. |
| **Visual Systems** | [references/visual-systems.md](./references/visual-systems.md) | Concentric radius (`ConcentricRectangle`), 4pt/4dp grid, 3-layer depth, iOS materials vs M3 tonal elevation, 60:30:10, Display P3 / HCT / OKLCH. |
| **Typography & Layout** | [references/typography-and-layout.md](./references/typography-and-layout.md) | Tabular numerals (RN/Flutter/SwiftUI), Dynamic Type, truncation, widows, x-height, list CLS prevention, safe areas & keyboard insets. |
| **Components & Patterns** | [references/components-and-patterns.md](./references/components-and-patterns.md) | Bottom tabs vs hamburger, bottom sheets, searchable mobile combobox, universal search, nav stack vs breadcrumbs, lightbox, pull-to-refresh, offline-safe optimistic updates. |
| **Motion & Physics** | [references/motion-and-physics.md](./references/motion-and-physics.md) | 120Hz springs, interruptibility, origin awareness, `.matchedTransitionSource` + `.navigationTransition(.zoom)`, Hero, morphs, rolling numbers, stagger caps, scroll snap, rubber banding, fling, anticipation, squash & stretch, exaggeration. |
| **Component Transitions** | [references/component-transitions.md](./references/component-transitions.md) | Material 3 Expressive spatial vs. effects springs + Apple Fluid open/close choreography (buttons/symbol replace, drag-linked drawer toggle, context menus, sheets, accordions, directional tabs, switches, stacked toasts) + inline click-to-edit & UI-thread sibling reflow rules. |
| **Micro-Interactions & Haptics** | [references/micro-interactions.md](./references/micro-interactions.md) | Haptics choreography table + all 11 mobile micro-interactions (`WITHOUT -> WITH` specs & timings). |
| **Shaders & Creative FX** | [references/shader-and-creative-fx.md](./references/shader-and-creative-fx.md) | Mobile-adapted flagship effects (grain dissolve, brushstroke/ink mask, colour flood, 3D product flip, touch momentum) via Skia SkSL, Flutter `FragmentProgram`, and SwiftUI Metal Shaders + thermal/battery fallbacks. |
| **UX Psychology & Ethics** | [references/ux-psychology-and-ethics.md](./references/ux-psychology-and-ethics.md) | Mobile Doherty threshold, Fitts's law & thumb reach map, Von Restorff, change blindness, honest labour illusion, peak-end rule, mobile dark-pattern refusal. |
| **Libraries & Native APIs** | [references/library-matrix.md](./references/library-matrix.md) | Side-by-side matrix across React Native / Expo (Fabric), Flutter (M3/Cupertino), and Native iOS (SwiftUI) + native-first guidance. |

## Common Mobile Mistakes

| Mistake | Fix |
| :--- | :--- |
| Desktop inline combobox dropdown clipped behind the soft keyboard. | Open a searchable bottom sheet or full-screen search modal with a sticky input. |
| Hamburger drawer hiding 3–5 primary app sections. | Use a native bottom tab bar (`UITabBar` / `NavigationBar` / Expo Router Tabs). |
| Custom sheet/lightbox dismissing only by drag distance, ignoring flick speed. | Dismiss when `translationY > 0.35 * height || (translationY > 20 && velocityY > 500)`. |
| Firing iOS/Android push-notification OS dialog on first cold launch. | Earn trust first; show a contextual pre-permission primer right after a value moment. |
| Animating `height`/`top` or running gesture math on the React Native JS thread. | Use Reanimated 4 worklets (`useSharedValue` + `useAnimatedStyle` with `transform`/`opacity`). |
| Relying on swipe-to-delete alone with no accessible fallback. | Always attach `accessibilityActions` (RN), `Semantics` (Flutter), or native `.swipeActions` (SwiftUI) + Undo toast. |
| Expanding a 4+ field inline form directly inside a mobile scroll view. | Promote multi-field edits to a multi-detent bottom sheet; keep only 1–2 field disclosures inline with `LinearTransition` / `AnimatedSize` / `.snappy` + keyboard scroll anchoring. |
