# Mobile Shaders & Flagship Creative Effects

Generic mobile templates feel flat when every screen only fades or pushes. On flagship onboarding flows, product showcases, brand launches, and consumer apps, **native GPU fragment shaders** and **physical 3D/touch mechanics** create unmistakable craft at 120Hz—**provided you respect battery, thermals, and touch ergonomics.**

> **Mobile Thermal & Scope Rule (Tier 3 / Flagship Only):** Use at most **ONE** shader or 3D centerpiece per screen. Pause shader clocks immediately when the screen backgrounds or scrolls off-viewport. Never burn GPU/battery with continuous 60fps noise shaders on static utility, banking, or form screens.

---

## Native GPU Shader Stacks (120Hz, Zero Bridge Overhead)

| Platform | Shader API | Language | Typical Usage |
| :--- | :--- | :--- | :--- |
| **React Native / Expo** | `@shopify/react-native-skia` (`Skia.RuntimeEffect.Make`) + Reanimated `useDerivedValue` uniforms | **SkSL** (GLSL-like) | Grain dissolves, liquid/ink masks, colour flood ripples, mesh gradients, particle bursts |
| **Flutter (Impeller)** | `FragmentProgram.fromAsset('shaders/fx.frag')` -> `FragmentShader` on `CustomPainter` or `ImageFiltered` | **GLSL** (`flutter/runtime_effect.glsl`) | AOT-compiled 120Hz dissolves, brushstroke masks, fluid distortion, glossy card shaders |
| **Native iOS (SwiftUI)** | `.colorEffect()`, `.distortionEffect()`, `.layerEffect()` backed by Xcode `ShaderLibrary` | **Metal (`[[stitchable]]`)** | Zero-overhead pixel dissolves, liquid ripples, frosted refraction, tactile sheen |

---

## Translating the 10 Flagship Web Effects to Mobile

Not every desktop WebGL showcase belongs on a phone. Classify before building:

| Effect | Mobile Viability | Best Mobile Implementation |
| :--- | :--- | :--- |
| **Grain dissolve reveal** | **Excellent (Native GPU)** | SkSL / Flutter `.frag` / Metal `.layerEffect` mixing two textures via `smoothstep(progress, progress + edge, noise)` driven by drag, toggle, or scroll. |
| **Colour flood transition** | **Excellent** | Circular or organic wave clip reveal from tapped swatch (`Skia` mask, Flutter `ClipPath`/shader, SwiftUI `.mask`/Metal) + light haptic + theme update (`<=550ms`). |
| **Brushstroke transition** | **Excellent** | Monochrome paper/brush mask texture inside a fragment shader scrubbing between onboarding/story cards via pager offset. |
| **3D product flip** | **Excellent** | Touch-drag (or subtle gyroscope tilt via `expo-sensors` / `CoreMotion`) rotating a 3D card/box (`perspective` + `rotateY` for flat packaging; `expo-gl`/`three` or `RealityKit`/`SceneKit` for curved 3D products) synced with readable native specs below. |
| **Object click / drag momentum** | **Good (Touch-Adapted)** | Replace hover-only cursor tricks with **tap/flick impulse + Reanimated/SwiftUI spring tether** (or `Matter.js` / `Forge2D` in Flutter Flame) knocking nearby pills/letters slightly before snapping cleanly back. |
| **Liquid touch reveal** | **Good (Touch-Adapted)** | Phones lack hover cursors—adapt cursor ink reveal into **finger-drag / press-to-reveal ink mask** in Skia / Flutter `FragmentShader` / Metal `.distortionEffect`. |
| **Agentic / live layout build** | **Good (Onboarding Only)** | Short (`<=1.6s`) choreographed Rive animation or staggered spring assembly on first-run onboarding—never block tap-through or replay on every launch. |
| **Hyperspace Z-axis tunnel** | **Situational (Lookbooks)** | Use stacked 3D depth cards (`scrollTransition` in SwiftUI / Reanimated `interpolate` scale+translateY+opacity) + `tabular-nums` counter (`01/48`) rather than heavy WebGL corridors. |
| **Particle assembly (90k dots)** | **Degrade on Mobile** | 90k real-time 3D points throttle mobile GPUs and drain battery. Scale down to **`<=10k` GPU points** in Metal/Skia/WebGPU OR ship a crisp **Rive state machine / compressed HEVC-alpha / MP4 scrubbed by scroll**! |
| **3D page flythrough** | **Degrade on Mobile** | Full glTF flythroughs bloat app binaries and heat phones. Prefer **RealityKit/ARKit** (iOS native product inspect) OR scroll-scrubbed pre-rendered keyframe video/Rive sequence with native HUD overlays. |

---

## Minimal Cross-Platform Grain Dissolve Pattern

### React Native (Skia SkSL)
```tsx
import { Canvas, Fill, Shader, Skia } from '@shopify/react-native-skia';
import { useDerivedValue } from 'react-native-reanimated';

const dissolveEffect = Skia.RuntimeEffect.Make(`
  uniform float u_progress;
  uniform float2 u_res;
  uniform shader u_imgA;
  uniform shader u_imgB;
  half4 main(float2 xy) {
    float2 uv = xy / u_res;
    float grain = fract(sin(dot(uv * 280.0, float2(12.9898, 78.233))) * 43758.5453);
    float mask = smoothstep(u_progress - 0.08, u_progress + 0.08, uv.x * 0.7 + grain * 0.3);
    return mix(u_imgB.eval(xy), u_imgA.eval(xy), mask);
  }
`)!;
// Gate with useReducedMotion() -> swap to simple opacity crossfade when true.
```

### SwiftUI (Metal `.layerEffect`)
```metal
#include <metal_stdlib>
#include <SwiftUI/SwiftUI_Metal.h>
using namespace metal;

[[ stitchable ]] half4 grainDissolve(
    float2 pos, SwiftUI::Layer layer, float2 size, float progress
) {
    float2 uv = pos / size;
    float grain = fract(sin(dot(uv * 280.0, float2(12.9898, 78.233))) * 43758.5453);
    float alpha = smoothstep(progress - 0.08, progress + 0.08, uv.x * 0.7 + grain * 0.3);
    return layer.sample(pos) * half(alpha);
}
```

---

## Non-Negotiable Mobile Creative Guardrails

1. **Reduce Motion Gate:** Check `useReducedMotion()` (RN), `MediaQuery.disableAnimationsOf(context)` (Flutter), or `@Environment(\.accessibilityReduceMotion)` (SwiftUI). Degrade shaders, 3D flips, and particle morphs to crisp `<=180ms` opacity fades.
2. **Low-Power / Thermal Lifecycle:** Stop `TimelineView` / Reanimated clocks / `Ticker` loops when `AppState !== 'active'` or view leaves screen (`useFocusEffect` / `onDisappear`).
3. **App Size & Cold-Start Budget:** Never bundle 30MB uncompressed 3D assets inside initial app launch; lazy-fetch heavy showcase assets on demand with native placeholder states.
