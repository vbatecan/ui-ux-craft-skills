# Mobile Navigation, Components & Interaction Patterns

Design mobile components around **one-handed thumb ergonomics**, **native gesture expectations**, and **soft keyboard realities**.

---

## 1. Bottom Tab Bar vs. Hamburger Menu (Tier 1 / Tier 2)

- **Primary Navigation (`3–5` top-level routes):** ALWAYS use a **persistent bottom tab bar** (native `UITabBar` / SwiftUI `TabView`, Flutter `NavigationBar` / `CupertinoTabBar`, Expo Router `Tabs` or native tabs). Tabs keep core destinations visible and inside the bottom thumb zone.
- **Hamburger Drawer (Strict Overflow Only):** Never bury top-level app navigation in a top-left hamburger menu—top-left is the hardest corner for right-handed thumbs to reach, and hidden nav tanks engagement. Reserve side drawers strictly for workspace switching or deep secondary utilities (`>6` destinations).

---

## 2. Bottom Sheet (Tier 2 — Mobile Workhorse)

The premier mobile modal container for filters, checkout summaries, share menus, pickers, and quick detail views.

- **Essential Mechanics:**
  - Drag handle pill (`36×4–5pt`), multi-detent snap points (e.g., `50%`, `90%`, or dynamic content height), dim backdrop, rubber-band overdrag, and **fling velocity dismissal**.
  - Must coordinate nested scrolling (sheet drags down only when inner scroll offset `y == 0`) and shift cleanly above the soft keyboard when containing text inputs.
- **Best Picks:**
  - **RN/Expo:** `@gorhom/bottom-sheet` v5+ (Reanimated 4 + Gesture Handler, `BottomSheetFlatList`, `BottomSheetTextInput`) OR `react-native-true-sheet` / Expo Router native `formSheet` for lightweight native OS sheets.
  - **Flutter:** `wolt_modal_sheet` (multi-page flows with smooth height morph) or native `showModalBottomSheet(isScrollControlled: true, useSafeArea: true)`.
  - **SwiftUI:** Native `.sheet` + `.presentationDetents([.medium, .large])` + `.presentationDragIndicator(.visible)` + `.presentationCornerRadius(...)`.

---

## 3. Mobile Combobox & Command Palette Adaptation (Tier 2)

Desktop inline dropdowns and `⌘K` keyboard overlays fail on touchscreens because the soft keyboard covers the bottom half of the screen.

- **Combobox Adaptation:** Trigger a **searchable Bottom Sheet** (`.large` detent) or **full-screen search modal** with:
  1. Auto-focused sticky search input at the top (`clearButtonMode` enabled).
  2. Quick-filter chips / recent selections before typing.
  3. Large `>=48pt` tap rows + `.scrollDismissesKeyboard(.interactively)` as the user scrolls results.
- **Command Palette Adaptation:** On mobile, translate `⌘K` into a **Universal Search / Spotlight trigger** (top search bar, dedicated Search tab, or pull-down-on-home gesture) that searches entities + quick actions in one fast sheet. Keep `⌘K` hardware keyboard shortcut support for iPadOS!

---

## 4. Navigation Stack vs. Breadcrumbs (Tier 2)

- **Default Mobile Hierarchy:** Use native push/pop **Navigation Stacks** with interactive edge-swipe back gesture (`interactivePopGestureRecognizer` / predictive back on Android) and a clear parent title or large-to-inline collapsing navigation bar.
- **When Breadcrumbs Make Sense on Mobile:** Deep folder/file managers (Google Drive, Files, Notion trees) using a single horizontally scrollable breadcrumb chip rail (`scroll-to-end` by default) so users can jump up 3 levels in one tap.

---

## 5. Media Lightbox / Full-Screen Viewer (Tier 2)

- **Origin Continuity:** Expand directly from the tapped feed thumbnail via shared element / zoom transition (`navigationTransition(.zoom)` in SwiftUI, `Hero` in Flutter, Reanimated shared transition in RN).
- **Mandatory Touch Physics:**
  1. Pinch-to-zoom (`1×`–`4×`) with rubber-band bounce past limits.
  2. Double-tap to zoom in at tap point / reset to `1×`.
  3. Vertical drag & **fling-to-dismiss** when zoomed at `1×`: interpolate backdrop opacity from `1 -> 0` and scale thumbnail down proportionally; spring back if user releases early!
  4. Always include a visible accessible Close (`×`) button (`>=44pt` target) inside the top safe area for assistive tech and one-handed taps.

---

## 6. Pull to Refresh (Tier 2 — Native First)

Users instinctively pull down on feeds, inboxes, and dashboards to fetch fresh data.

- **Always prefer platform-native controls** (they automatically match OS spring tension and accessibility announcements):
  - **RN/Expo:** Native `RefreshControl` on `FlashList`/`ScrollView` (or custom Reanimated Lottie/Skia header only if brand-critical—never block native scroll bounce).
  - **Flutter:** `RefreshIndicator.adaptive(onRefresh: ...)` (Cupertino spinner on iOS, Material indicator on Android).
  - **SwiftUI:** `.refreshable { await store.reload() }`.
- Pair the pull-release threshold with a subtle selection/light impact haptic if implementing a custom indicator (iOS native `.refreshable` already includes tactile feedback).

---

## 7. Local-First Optimistic Updates & Offline Reconciliation (Tier 2)

Mobile networks drop in elevators, subways, and spotty LTE. Waiting on a round-trip HTTP response for a like, save, or cart quantity change feels broken.

- **Pattern:**
  1. Mutate local state immediately (`<16ms`) + fire light haptic + subtle micro-animation.
  2. Persist mutation to a local queue / cache (TanStack Query persistence, Legend-State/WatermelonDB, Drift/Riverpod, SwiftData).
  3. On network failure: retry with backoff if offline (show subtle `"Pending sync"` indicator) OR roll back cleanly with a non-blocking banner/snackbar and `"Retry"` action.
- **Hard Guardrail:** NEVER optimistically confirm payments, order placement, irreversible account deletion, or inventory-locked reservations—morph the submit button into a loading state until server confirmation returns.
