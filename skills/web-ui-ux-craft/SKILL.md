---
name: web-ui-ux-craft
description: >-
  Use when designing, implementing, polishing, or auditing web UI/UX, CSS
  layouts, typography, color systems, components, motion physics, or
  micro-interactions in React, Next.js, Vue, Nuxt, Svelte, or vanilla web apps.
---

# Web UI/UX Craft

## Overview

High-craft web interfaces feel fast, clear, and physically grounded—never noisy or manipulative. Apply visual geometry, typography, motion physics, and micro-interactions **situationally**: universal ergonomics stay on by default; expressive motion is earned by product context.

## Upfront Calibration (Before Writing Code)

1. **Codebase-First Rule:** Check for an existing `DESIGN.md`, Tailwind config, or CSS token system first—preserve established brand identity over inventing new defaults.
2. **Pick 1 Mode + 3 Dials (`1–10`):**
   - **Mode:** `Operate` (SaaS/tools) · `Persuade` (landing/launch) · `Read` (docs/editorial) · `Experience` (flagship/portfolio).
   - **Dials:** `DESIGN_VARIANCE` (symmetry -> asymmetry), `MOTION_INTENSITY` (subtle -> cinematic), `VISUAL_DENSITY` (spacious -> dense).
3. **Avoid Both Slop Waves:** Never default blindly to Wave 1 (dark indigo/purple glows, 3 equal icon cards, buzzword copy, fake testimonials) OR Wave 2 (cream + terracotta + serif + `01 ·` mono eyebrows everywhere). Ground palette, type, and copy in the actual product domain.

## Practicality Triage (Apply Before Coding)

Classify every requested technique into one of three tiers before implementing:

| Tier | Rule | Practices |
| :--- | :--- | :--- |
| **Tier 1: Universal Defaults** | Apply by default unless technically blocked. | 4-Point Spacing, Concentric Border Radius, Three-Layer Depth, Surface Elevation (light + dark), 60:30:10 Color Rule, OKLCH Tokens, Tabular Numbers, Layout Shift (CLS) Prevention, Safe Area (`env()` + `100dvh`), Truncation, x-height & Metric Fallbacks, Fitts's Law, Doherty Threshold (`<400ms`), Von Restorff Effect, Interruptible Motion, Dark Pattern Refusal. |
| **Tier 2: Contextual Fit** | Apply only when information architecture, density, or viewport benefits. | Bottom Sheet (mobile web), Command Palette (`⌘K`), Combobox, Breadcrumbs, Lightbox, Pull to Refresh (PWA only), Optimistic Update, Hamburger Menu (overflow only), Widow Control (`text-wrap`), Skeleton Screens & Skeleton-to-Content Transition, Origin Awareness, Shared Element Transition, Morph, Scroll Snap, Rubber Banding, Fling, Connected Progress Indicators, Real-Time Input Feedback, Elastic Overscroll, Swipe-to-Action, Selection-Aware Floating Toolbar, Animated Empty-State Transition, Change Blindness Cues, Honest Labour Illusion, Peak-End Rule. |
| **Tier 3: High Restraint** | Use selectively for consumer, editorial, brand flagship, or milestone moments. **Omit** in dense enterprise/financial workflows. | Drop Cap (long-form editorial only), Ligatures (editorial/code, off in strict inputs), Rolling Numbers (skip at 60fps telemetry), Staggering (first load only, cap `<300ms`), Anticipation (subtle press only, zero added delay), Squash & Stretch, Exaggeration, Animated Theme Switching, Hold-to-Confirm (high-stakes destructive + keyboard fallback), Particle Burst Feedback (milestones only), Multi-Selection Stacking (visual galleries/boards), Signature WebGL/3D/Shader Effects (liquid reveal, particle assembly, agentic build, 3D flythrough, physics momentum, hyperspace tunnel, 3D product flip, grain dissolve, colour flood, brushstroke transitions — max 1 hero effect per flagship page). |

## Non-Negotiable Web Invariants

1. **Compositor-Only Motion**: Animate `transform`, `opacity`, and `clip-path` only. Never animate `width`, `height`, `top`, `left`, `margin`, or `padding` on hot paths (use FLIP / Motion `layout` or `grid-template-rows` when size must change).
2. **Reduced Motion Contract**: Honor `@media (prefers-reduced-motion: reduce)` on every animation, parallax, circular reveal, and particle effect. Replace spatial movement with fast opacity crossfades (`<=150ms`) or instant state switches—never delete functional state feedback.
3. **Pointer & Touch Parity**: Gate hover-only effects with `@media (hover: hover) and (pointer: fine)`. Every gesture-only web control (swipe-to-action, hold-to-confirm, long-press) MUST ship a visible mouse/keyboard equivalent.
4. **Zero Dark Patterns**: Refuse confirmshaming, hidden opt-outs, fake countdowns/scarcity, pre-checked paid add-ons, roach-motel cancellations, disguised ads, and fake loading delays. Push back directly with ethical alternatives.
5. **Accessibility Baseline**: Enforce WCAG AA contrast (`>=4.5:1` body, `>=3:1` large/UI), visible `:focus-visible` rings, semantic landmarks/ARIA states, and keyboard navigation (`Tab`, `Esc`, `Arrow` keys).
6. **Verify Rendered Craft**: Run `python3 scripts/slop-scan.py <target>` to catch deterministic UI/copy smells, then visually verify rendered desktop (`1440×900`) and mobile (`390×844`) viewports before declaring UI polish done.

## Quick Reference (Load Only What You Need)

| Domain | Reference | Key Topics Covered |
| :--- | :--- | :--- |
| **Anti-Slop & Verification** | [references/anti-slop-playbook.md](./references/anti-slop-playbook.md) | Wave 1 & Wave 2 AI-slop smells, copy & data authenticity, Mode + 3-Dial calibration, `DESIGN.md` anchor, `Distill`/`De-Cardify`/`Quieter`/`Bolder` lenses, deterministic scan + visual check. |
| **Visual Systems** | [references/visual-systems.md](./references/visual-systems.md) | Concentric border radius, 4-pt spacing, 3-layer depth, light/dark surface elevation, 60:30:10 color rule, OKLCH tokens. |
| **Typography & Layout** | [references/typography-and-layout.md](./references/typography-and-layout.md) | Tabular numbers, widows (`text-wrap`), truncation, x-height & fallback metrics, ligatures, drop caps, CLS prevention, safe areas & `100dvh`. |
| **Components & Patterns** | [references/components-and-patterns.md](./references/components-and-patterns.md) | Hamburger menu tradeoffs, bottom sheets, command palettes, comboboxes, breadcrumbs, lightboxes, pull-to-refresh, optimistic updates. |
| **Motion & Physics** | [references/motion-and-physics.md](./references/motion-and-physics.md) | Interruptible springs, origin awareness, shared elements, button morphs, rolling numbers, stagger caps, scroll snap, rubber banding, fling, anticipation, squash & stretch, exaggeration. |
| **Component Transitions** | [references/component-transitions.md](./references/component-transitions.md) | Open/close choreography for 13 controls (buttons/icon swaps, 2-stage hamburger, dropdowns + `safePolygon`, warmup tooltips, modals, sheets, zero-JS `@starting-style`/`interpolate-size` accordions, directional tabs, Stripe morphing nav, switches, Sonner toasts, `⌘K`) + inline click-to-edit, button-to-form morphs, `useMeasure` height reveal & sibling/scroll-anchor stability. |
| **Micro-Interactions** | [references/micro-interactions.md](./references/micro-interactions.md) | All 11 micro-interactions (`WITHOUT -> WITH` specs): animated theme switch, connected progress, skeleton-to-content, real-time input feedback, elastic overscroll, swipe-to-action, hold-to-confirm, selection toolbar, particle burst, multi-select stacking, empty states. |
| **Signature Effects** | [references/signature-effects.md](./references/signature-effects.md) | 10 anti-AI-slop creative/flagship effects (liquid cursor reveal, particle assembly, agentic build, 3D flythrough, click momentum, hyperspace tunnel, 3D product flip, grain dissolve, colour flood, brushstroke transitions) + WebGL/shader/mobile fallback guardrails. |
| **UX Psychology & Ethics** | [references/ux-psychology-and-ethics.md](./references/ux-psychology-and-ethics.md) | Doherty threshold, Fitts's law, Von Restorff effect, change blindness, honest labour illusion, peak-end rule, dark-pattern refusal guide. |
| **Libraries & Frameworks** | [references/library-matrix.md](./references/library-matrix.md) | Curated CSS/Web API, React/Next.js, Vue/Nuxt, and Svelte/SvelteKit library matrix + native-over-library rules. |

## Common Mistakes

| Mistake | Fix |
| :--- | :--- |
| Same `border-radius` on outer card and padded inner box (`rounded-2xl` inside `rounded-2xl`). | Compute `R_inner = max(0, R_outer - padding)` or adjust outer radius (`rounded-3xl p-4` -> inner `rounded-lg`). |
| Staggering 30+ list rows at 80ms each (2.4s delay). | Cap total stagger sequence at `<=300ms` (`20–35ms` step) and animate only visible first-paint items. |
| Adding fake `setTimeout` delays for "labour illusion". | Never slow fast actions. Show real step progress only for genuinely slow async jobs (`>1.5s`). |
| Using desktop hamburger drawer for 4–5 main routes. | Show persistent top/side nav on desktop and bottom tab bar on mobile; reserve hamburger for overflow. |
| Drop shadows alone on dark mode surfaces. | Step up surface luminance per layer + add a subtle `1px` top/outer hairline (`oklch(100% 0 0 / 0.08)`). |
| Using `100vh` on mobile web or omitting `viewport-fit=cover`. | Use `100dvh` + `env(safe-area-inset-*)` so fixed bars never sit under browser chrome or home indicators. |
| Shipping swipe-to-delete or hold-to-confirm without desktop/keyboard equivalents. | Always expose hover/menu buttons and keyboard `Enter`/`Space` or dialog confirmation paths. |
| Mounting inline edit forms or collapsible tables in 1 frame, snapping lower sections down. | Promote `>=4`-field edits to a popover/sheet; for compact inline edits use same-box-model CSS (`field-sizing: content`), `interpolate-size` / `useMeasure` height springs, and `layout="position"` sibling glide. |
