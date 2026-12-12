# UI/UX Craft Skills

Two progressive-disclosure agent skills—**`web-ui-ux-craft`** and **`mobile-ui-ux-craft`**—for designing, building, polishing, and auditing high-craft web and mobile interfaces.

Built around **situational pragmatism**: universal ergonomics stay on by default, contextual patterns activate when product fit calls for them, and flagship creative effects stay disciplined behind strict accessibility, reduced-motion, performance, and anti-dark-pattern guardrails.

---

## Included Skills

### 1. `web-ui-ux-craft` (`skills/web-ui-ux-craft/`)
Covers **React / Next.js**, **Vue / Nuxt**, **Svelte / SvelteKit**, and **modern vanilla CSS / Web APIs**:
- **Anti-Slop Playbook & Deterministic Scanner:** Codebase-first rule (`DESIGN.md`), Mode (`Operate`/`Persuade`/`Read`/`Experience`) + 3-Dial calibration (`DESIGN_VARIANCE`, `MOTION_INTENSITY`, `VISUAL_DENSITY`), Wave 1 & Wave 2 AI-slop smell catalog, copy/data authenticity rules, `Distill`/`De-Cardify`/`Quieter`/`Bolder` refinement lenses, bundled `scripts/slop-scan.py`, and closed-loop desktop/mobile visual verification.
- **Visual Systems:** Concentric border radius, 4-pt grid, 3-layer depth, light/dark surface elevation, 60:30:10 color rule, OKLCH tokens.
- **Typography & Layout:** Tabular numbers, widows (`text-wrap: balance`/`pretty`), truncation, x-height & fallback metrics, ligatures, editorial drop caps, CLS prevention, safe areas & `100dvh`.
- **Components & Patterns:** Hamburger menu tradeoffs, bottom sheets (`vaul`), command palettes (`cmdk`), comboboxes, breadcrumbs, lightboxes, pull-to-refresh caveats, optimistic updates, accessible dialogs.
- **Motion, Component Transitions & Physics:** Interruptible springs, 13-component open/close choreography (buttons, 2-stage hamburger, dropdowns + `safePolygon`, warmup tooltips, zero-JS `@starting-style`/`interpolate-size` dialogs & accordions, Stripe morphing nav, Sonner toast stacks), origin awareness, shared elements, morphs, rolling numbers (`@number-flow`), stagger budgets, scroll snap, rubber banding, fling velocity.
- **11 Micro-Interactions (`WITHOUT -> WITH`):** View Transitions circular theme switch, `220ms` connected progress indicators, zero-CLS skeleton-to-content crossfade, live per-keystroke input feedback, elastic overscroll, progressive swipe-to-action + desktop parity, `1.2s` hold-to-confirm, Floating UI selection toolbar, `350ms` particle burst, fanned multi-selection drag stacking, `200ms collapse -> 220ms rise` empty states.
- **10 Anti-AI-Slop Signature Effects:** Liquid cursor reveal, GPU particle assembly, agentic multi-cursor build, 3D page flythrough, object click momentum, hyperspace tunnel, 3D product flip, grain dissolve shader, colour flood transition, brushstroke transition (with R3F / TresJS / Threlte, GSAP `ScrollTrigger`, `lenis`, Rapier/Matter.js, and fallback guardrails).
- **UX Psychology & Ethics:** Doherty threshold (`<400ms`), Fitts's law, Von Restorff effect, change blindness, honest labour illusion, peak-end rule, and a strict dark-pattern refusal checklist.

### 2. `mobile-ui-ux-craft` (`skills/mobile-ui-ux-craft/`)
Covers **React Native / Expo (Fabric + Reanimated 4)**, **Flutter (Material 3 / Cupertino / Impeller)**, and **Native iOS (SwiftUI / Metal)**:
- **Anti-Slop Playbook & Deterministic Scanner:** Mobile-specific Wave 1 & Wave 2 smell catalog (de-cardifying bubbly shadows, killing decorative circle icon spam, native OS idioms), Mode + 3-Dial calibration, `Native-ize`/`De-Cardify`/`Distill` lenses, bundled `scripts/slop-scan.py` (flags `allowFontScaling={false}`, `useNativeDriver: false`, legacy `Swipeable`, blurry shadows, buzzwords, missing Reduce Motion), and simulator/device visual checks.
- **Visual Systems:** Hardware & nested concentric corners (`ConcentricRectangle`, `ContainerRelativeShape`, `borderCurve: 'continuous'`), 4pt/4dp grid, 3-layer depth, iOS materials vs. M3 tonal elevation, OLED halation prevention, OKLCH -> Display P3 / HCT.
- **Typography & Layout:** Tabular digits across RN/Flutter/SwiftUI, Dynamic Type (up to 200%), RTL & High Contrast, truncation, list CLS prevention, safe areas & soft keyboard insets.
- **Components & Patterns:** Bottom tab bars vs. drawers, multi-detent bottom sheets (`@gorhom/bottom-sheet` v5, `react-native-true-sheet`, `wolt_modal_sheet`, `.presentationDetents`), searchable mobile comboboxes, media lightboxes, native pull-to-refresh, offline-safe optimistic updates.
- **Motion, Component Transitions, Micro-Interactions & Haptics:** 120Hz UI-thread springs, Material 3 Expressive spatial vs. effects spring tokens + Apple Fluid open/close choreography (buttons, context menus, sheets, accordions, switches, stacked toasts), `.matchedTransitionSource` + `.navigationTransition(.zoom)`, `Hero`, `.contentTransition(.numericText())`, `ReanimatedSwipeable`, `flutter_slidable`, `skeletonizer`, haptics choreography table, and all 11 calibrated micro-interactions.
- **Shaders & Creative FX:** Mobile-adapted flagship shaders via RN Skia (`RuntimeEffect`/SkSL), Flutter `FragmentProgram`/Impeller, and SwiftUI Metal Shaders (`.colorEffect`/`.distortionEffect`/`.layerEffect`) with thermal/battery degradation rules.

---

## Installation

### Quick Install (`skills` CLI)
```bash
npx skills add vbatecan/ui-ux-craft-skills
```

### Codex CLI / Claude Code / Gemini CLI / Antigravity (Manual)
Clone and symlink or copy into `~/.agents/skills/`:
```bash
git clone https://github.com/vbatecan/ui-ux-craft-skills.git
mkdir -p ~/.agents/skills
ln -s "$(pwd)/ui-ux-craft-skills/skills/web-ui-ux-craft" ~/.agents/skills/web-ui-ux-craft
ln -s "$(pwd)/ui-ux-craft-skills/skills/mobile-ui-ux-craft" ~/.agents/skills/mobile-ui-ux-craft
```

For **Antigravity** global discovery across all workspaces, add `~/.agents/skills` to `~/.gemini/config/skills.json`:
```json
{
  "entries": [
    {
      "path": "~/.agents/skills",
      "include_only": ["web-ui-ux-craft", "mobile-ui-ux-craft"]
    }
  ]
}
```

---

## Usage Examples

- **Web:** *"Use `web-ui-ux-craft` to build a responsive pricing & checkout drawer in React + Tailwind with dark mode OKLCH elevation, rolling prices, and a morphing Pay button."*
- **Mobile:** *"Use `mobile-ui-ux-craft` to build an Expo feed + cart with `ReanimatedSwipeable` threshold haptics, a multi-detent checkout sheet, and `skeletonizer`/Reanimated zero-CLS loading."*
- **Codex CLI:** Invoke explicitly via `$web-ui-ux-craft`, `$mobile-ui-ux-craft`, or `/skills`.

---

## License

MIT
