# Signature Web Effects ("Anti-AI-Slop" Creative & Flagship Craft)

Generic AI-generated websites share unmistakable telltale habits: purple-on-black gradient bento grids, floating glow blobs, stock fade-up-on-scroll cards, and identical template layouts with zero bespoke interaction.

Use this guide for **brand flagships, product launches, agency portfolios, interactive showcases, and editorial storytelling** where a single memorable, physical signature mechanic defines the experience.

> **Hard Scope Rule (Tier 3 / Flagship Only):** Pick **ONE** hero signature effect per page/experience—never stack 5 WebGL scenes together. **NEVER** put 3D flythroughs, 90k particle fields, or rigid-body physics inside dense SaaS dashboards, billing tables, or checkout forms.

---

## Anti-AI-Slop Audit (Before Building a Landing Page)

| Generic "AI Slop" Default | Bespoke High-Craft Upgrade |
| :--- | :--- |
| Same uniform `fade-up` on every section | One signature physical/shader mechanic tied directly to the product metaphor |
| Decorative blurred neon blobs behind cards | Intentional art direction: crisp typography, 60:30:10 palette, real lighting or tactile texture |
| Static product mockup PNG | Interactive 3D product flip, cutaway flythrough, or live-assembled preview |
| Generic theme snap / tab switch | Origin-aware View Transition, colour flood, or noise/brushstroke reveal |
| Wall of stock feature cards | Scroll-scrubbed storytelling scene synced cleanly with concise HTML copy |

---

## Non-Negotiable Guardrails for Heavy Creative Effects

1. **Lazy-Load & Intersection-Gate:** Dynamically `import()` Three.js / Rapier / shaders below the fold, and pause `requestAnimationFrame` loops whenever the canvas is off-screen (`IntersectionObserver`) or `document.hidden === true`.
2. **Reduced Motion & Low-Power Fallback:** Under `prefers-reduced-motion: reduce`, low battery, or weak mobile GPUs (`hardwareConcurrency <= 4` / WebGL unavailable), swap cleanly to a high-craft static poster, subtle crossfade, or lightweight compressed MP4/WebM loop—never a blank black box or 8 FPS stutter.
3. **Real HTML Semantics Underneath:** Keep headlines, links, and copy as real accessible DOM nodes (or `sr-only` / synced HTML overlays) so SEO, `Ctrl+F`, copy/paste, and screen readers still work.
4. **DPR & Draw-Call Discipline:** Clamp `devicePixelRatio` (`Math.min(window.devicePixelRatio, 2)`), compress glTF models with Draco/Meshopt + KTX2 textures, and keep initial hero bundle fast (**Doherty Threshold**).

---

## The 10 Signature Website Effects

### 01. Liquid Cursor Reveal
Fluid ink/liquid ripples dynamically under the pointer, acting as an alpha mask that reveals moving video or rich photography *inside* giant display typography.
- **How it works:** Render a 2D Navier-Stokes fluid sim or smoothed metaball/trails offscreen `<canvas>` (or WebGL FBO ping-pong buffer), then composite it with giant display text (`mask-image` / WebGL fragment shader alpha mask) over an autoplay muted `<video>` layer.
- **Use when:** Creative studio heroes, bold typographic landing headers.
- **Mobile fallback:** Auto-drifting subtle fluid mask or gentle touch-drag trail (no hover cursor on phones).

### 02. Particle Assembly (Scroll-Scrubbed GPU Morphing)
Tens of thousands of GPU points (`THREE.Points` / `BufferGeometry` or WebGPU compute) smoothly morphing between 3D target silhouettes (sphere -> DNA double helix -> terrain wave -> vortex -> galaxy) driven by scroll progress.
- **How it works:** Precompute target XYZ vertex position attributes (sampled from glTF meshes or parametric math) into `BufferAttribute`s, interpolate `mix(posA, posB, uProgress)` + curl-noise scatter *entirely in the vertex shader* (zero per-frame JS loops over 50k vertices!), and scrub `uProgress` via **GSAP `ScrollTrigger` + `lenis`**.
- **Guardrail:** Scale point count by device tier (`80k` desktop -> `15–20k` mobile -> static/subtle CSS poster under reduced motion).

### 03. Agentic / Live Collaborative Build
Scripted multi-cursor swarm constructs the hero layout live on arrival—dragging bounding boxes, alignment guides, display typography, and highlight blocks like an active Figma multiplayer canvas.
- **How it works:** Pure DOM + **Motion** or **GSAP Timeline** (zero WebGL needed!): animate 8–20 lightweight SVG cursors along cubic Bézier paths synced with element scale/clip reveals and selection-frame outlines.
- **Guardrail:** Keep total assembly fast (`1.4–2.4s`), run once per session (`sessionStorage`), and ensure interactive CTA buttons are clickable immediately—never lock scrolling during the intro.

### 04. 3D Page Flythrough
Scroll-scrubbed 3D camera gliding along a `CatmullRomCurve3` spline through a physical scene (e.g., exterior airplane -> roof cutaway -> zooming into cabin seat looking out the window) with synchronized HTML copy overlays.
- **How it works:** Load a Draco-compressed glTF scene in **React Three Fiber** (`@react-three/fiber` + `@react-three/drei`), **TresJS** (Vue), or **Threlte** (Svelte); drive camera position, `lookAt` target, and cutaway clip/opacity from a unified scroll timeline (`lenis` + `ScrollTrigger`).
- **Guardrail:** Export baked lighting/AO maps to avoid expensive real-time shadows; provide a smooth crossfaded frame sequence or poster fallback on low-end mobile GPUs.

### 05. Object Click Momentum (Physics + Elastic Tether)
Clicking or dragging a hero visual (e.g., tethered astronaut, hanging product, floating mascot) imparts real rigid-body velocity that collides with surrounding headline letters—tilting/knocking them off-axis—before a spring/rope constraint yanks the object back.
- **How it works:** Run **Rapier** (`@react-three/rapier` for 3D, `@dimforge/rapier2d-compat` or **`matter-js`** for lightweight 2D DOM physics) syncing body `{ x, y, rotation }` transforms onto individual letter `<span>`s via GPU `translate3d(...) rotate(...)` + Verlet/distance spring constraint for the tether SVG `<path>`.
- **Guardrail:** Keep initial headline legible at rest; restore letters smoothly via damped angular springs so typography never ends up unreadable.

### 06. Hyperspace Tunnel (Z-Axis Scroll Gallery)
Scroll moves the camera straight down a minimal 3D perspective corridor lined with floating lookbook/portfolio frames, paired with a crisp `tabular-nums` live counter (`01/48` -> `13/48`).
- **How it works:** Either **Three.js / R3F** planes positioned along `-Z` with camera dolly `camera.position.z = -progress * depth` (fog fade-in at far plane), OR lightweight CSS 3D `perspective` + `translateZ` for `<20` cards.
- **Guardrail:** Pair with normal keyboard/wheel scroll and an optional "Grid View" toggle so visitors who want to scan all 48 items quickly aren't trapped in linear scroll.

### 07. 3D Product Flip
Physical packaging or hardware rotates smoothly in 3D space (scroll-scrubbed or pointer-dragged) to reveal the back label, ingredient list, ports, or technical markings synchronized with side-by-side editorial copy.
- **How it works:**
  - Simple rectangular box/card: Zero-WebGL **CSS 3D** (`perspective: 1200px; transform-style: preserve-3d;` with 6 textured faces) — tiny bundle, crisp typography!
  - Curved bottle/device/packaging: **R3F / TresJS / Threlte** + Draco glTF + studio HDR environment map (`<Environment preset="studio" />`).
- **Rule:** Never force users to squint at tiny 3D label text alone—pair the 3D flip with readable HTML copy beside it.

### 08. Grain Dissolve Reveal (Noise-Threshold Shader)
Organic film-grain or simplex-noise sweep strips away one visual layer to expose another underneath (e.g., human portrait dissolving into robotic chassis, wireframe into finished product) driven by a toggle, hover, or scroll.
- **How it works:** Minimal GLSL fragment shader sampling `textureA`, `textureB`, and procedural hash/simplex grain:
  ```glsl
  float grain = fract(sin(dot(uv * 320.0, vec2(12.9898, 78.233))) * 43758.5453);
  float sweep = uv.x * 0.7 + grain * 0.3;
  float mask = smoothstep(uProgress - 0.08, uProgress + 0.08, sweep);
  gl_FragColor = mix(colorB, colorA, mask);
  ```
- **Why it works:** Costs almost zero GPU compared to 3D scenes, runs at 60/120fps even on mid-range phones, and degrades cleanly to a simple opacity crossfade under `prefers-reduced-motion`.

### 09. Colour Flood Transition
Selecting a palette swatch triggers a physicalized full-viewport flood (e.g., tilted 3D paint bucket pouring across the canvas, or an expanding organic wave/clip-path) that becomes the entire page's theme.
- **How it works:** Combine a small focal animation (3D bucket tip or SVG wave/metaball) with either the **View Transitions API** expanding mask or a full-screen shader/SVG wave overlay, updating CSS OKLCH theme variables seamlessly once covered.
- **Guardrail:** Keep total flood duration `<= 600–750ms` and make swatch clicks **interruptible** so rapidly clicking 4 swatches never queues a 3-second backlog.

### 10. Brushstroke Transition
Scroll-scrubbed full-bleed painterly scenes transition through textured gouache/watercolor brushstrokes rather than mechanical hard cuts or generic crossfades.
- **How it works:** Use a tileable high-contrast monochrome brush-stroke / paper-grain displacement mask texture in a 2D WebGL fragment shader (`mix(sceneA, sceneB, smoothstep(uProgress - feather, uProgress + feather, brushMask.r))`) synced to scroll + floating editorial info cards.
- **Guardrail:** Preload next scene's WebP/AVIF texture ahead of scroll threshold so the transition never stalls mid-stroke.

---

## Smooth Scroll + Timeline Sync Pattern (`lenis` + `GSAP ScrollTrigger`)

When combining smooth inertia scrolling with scroll-scrubbed shaders or 3D cameras, always bind them to a single animation ticker to prevent jitter:

```ts
import Lenis from 'lenis';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

export function initSmoothScroll() {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return null;

  const lenis = new Lenis({ lerp: 0.1, smoothWheel: true });
  lenis.on('scroll', ScrollTrigger.update);

  const tick = (time: number) => lenis.raf(time * 1000);
  gsap.ticker.add(tick);
  gsap.ticker.lagSmoothing(0);

  return () => {
    gsap.ticker.remove(tick);
    lenis.destroy();
  };
}
```
