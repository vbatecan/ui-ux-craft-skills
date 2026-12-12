# Mobile Anti-Slop Playbook & Visual Verification

AI-generated mobile apps look synthetic in ways web-only checklists miss: bubbly web-card grids jammed onto 375pt screens, heavy blurry drop shadows, meaningless circular icon badges on every row, alien scroll physics, and fake placeholder data.

---

## 1. Upfront Calibration (Before Writing Code)

### Step A — Codebase & OS-First Rule
Inspect the existing app's theme tokens, navigation architecture, and platform target (iOS HIG / Material 3 / custom brand system) first. Existing project identity always wins over generic defaults.

### Step B — Pick 1 Mode + 3 Numeric Dials (`1–10`)
| Intent Mode | Mobile Examples | `DESIGN_VARIANCE` | `MOTION_INTENSITY` | `VISUAL_DENSITY` |
| :--- | :--- | :---: | :---: | :---: |
| **Operate** | Banking, productivity, ledger, settings, chat | `1–3` | `2–4` | `6–8` |
| **Persuade** | Onboarding, paywalls, product showcase | `4–7` | `4–6` | `3–5` |
| **Read** | News, reader, feed articles, notes | `2–4` | `1–3` | `4–5` |
| **Experience** | Consumer social, music, creative camera, flagship | `6–9` | `6–9` | `2–4` |

### Step C — Greenfield Mobile `DESIGN.md` Anchor
Commit upfront to:
- **Native surface system:** iOS materials/grouped backgrounds vs. Material 3 tonal surfaces (`surfaceContainer*`)—not web shadows.
- **Radius & border discipline:** Concentric corner formula (`R_inner = max(0, R_outer - pad)`), crisp `0.5pt`/`1dp` hairlines, restrained radii (`8–12pt` utility vs. continuous squircles for flagship cards).
- **Haptics & motion budget:** Map exact threshold moments (`selection`, `light`, `medium`, `success`, `error`); ban heavy spam.
- **Authentic domain data:** Real-looking prices, timestamps, states, and zero hallucinated social proof.

---

## 2. Mobile-Specific AI Slop Smells (Wave 1 & Wave 2)

| Mobile AI Slop Tell | Fix |
| :--- | :--- |
| **Web-brain chrome:** Top web navbars, hamburger drawer for 4 core tabs, or inline dropdown comboboxes clipped by the soft keyboard | Use native bottom tab bars (`3–5` tabs), push stacks with swipe-back, and searchable `.large` bottom sheets. |
| **Bubbly card soup:** Wrapping every row or KPI inside `rounded-2xl` / `BorderRadius.circular(16)` cards with blurry `elevation: 5` / `shadowRadius: 16` | **De-Cardify:** Use full-width scannable native rows (`left label · right tabular value`) separated by `0.5pt`/`1dp` inset hairlines, iOS grouped lists, or M3 tonal elevation. |
| **Circular icon badge spam:** Tinted circle icon next to every list title even when the text is self-explanatory | Delete decorative icons; rely on font weight (`600` primary / `400` muted secondary), spacing, and tabular data alignment. |
| **Purple/indigo default glow cards** (Wave 1) OR **cold monochrome brutalist wireframes ignoring OS conventions** (Wave 2) | Root color in the product's domain + native semantic surfaces (Display P3 / M3 HCT `ColorScheme.fromSeed`). |
| **Emoji headings (`🚀 Get Started`, `⚙️ Settings`)** | Use SF Symbols (SwiftUI), Material Symbols (Flutter), or a single crisp SVG icon pack (`lucide-react-native` / `expo-symbols`). |
| **Happy-path-only screens:** Missing empty states, zero-CLS skeletons, offline/error recovery, keyboard avoidance, and Dynamic Type 200% reflow | Treat empty, loading, error, offline, and large-text states as mandatory Day-1 screens. |
| **Alien motion:** Static hard jumps, JS-thread laggy animations (`useNativeDriver: false`), or cartoon bounce on every tap | Use UI-thread springs (Reanimated 4 / Impeller / `.snappy`) and reserve playful bounce for rare consumer milestones. |

---

## 3. Copy & Data Authenticity Rules

1. **Plain, Actionable Labels:** Use direct 1–2 word mobile button labels (`"Pay $24.50"`, `"Archive"`, `"Save card"`)—never buzzword fluff (`"Elevate your journey"`, `"Unlock seamless sync"`).
2. **Zero Synthetic Proof or Fake Urgency:** Never fabricate `"Sarah Chen"`, `"TechCorp"`, `"99.99% rated"`, or client-resetting flash-sale countdown timers.
3. **Real Domain Sample Data:** Populate mock feeds/ledgers with believable line items, real ISO timestamps, variable-length titles (testing truncation!), and edge-case long currency numbers.

---

## 4. Iterative Refinement Lenses (Post-Draft Critique)

- **`Native-ize`:** Audit against iOS HIG & Material 3—replace custom web-like overlays, drawers, and shadows with native sheets, tab bars, pull-to-refresh, and tonal/material surfaces.
- **`De-Cardify`:** Strip nested cards and blurry drop shadows down to clean inset-grouped lists and `0.5pt`/`1dp` hairlines.
- **`Distill`:** Remove orphan icon badges, decorative pills, and redundant metadata lines so one-handed scanning takes `<2 seconds`.
- **`Quieter` / `Bolder`:** Dial down noisy gradients/haptics when cluttered, or sharpen the single bottom thumb-zone CTA (Von Restorff) when a screen feels flat.

---

## 5. Closed-Loop Mobile Verification

1. **Deterministic Static Scan:** Run the bundled scanner before finishing:
   ```bash
   python3 scripts/slop-scan.py src/
   ```
   Fix flagged buzzword copy, fake names, `allowFontScaling={false}`, `useNativeDriver: false`, legacy `Swipeable`, `MediaQuery.of(context)` rebuild traps, heavy blurry shadows, emoji UI headers, and missing Reduce Motion checks.
2. **Real Simulator / Device Visual Check:** Render on an iOS Simulator / Android Emulator (e.g., via `mobile-mcp` screenshot or local simulator) in **both light and dark mode**, with **soft keyboard open** and **large text scaling**, verifying safe areas, thumb reach, concentric corners, and visual rhythm. *(Delegate bulk screenshot audits to a vision subagent in long sessions.)*
