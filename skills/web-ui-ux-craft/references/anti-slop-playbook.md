# Web Anti-Slop Playbook & Visual Verification

AI-generated websites betray themselves not through one mistake, but through a **cluster of statistical defaults**. This guide prevents **both Wave 1 AI slop** (2024–2025 dark purple SaaS templates) and **Wave 2 AI slop** (generic "anti-slop" cream-and-serif monoculture).

---

## 1. Upfront Calibration (Before Writing Code)

### Step A — Codebase-First Rule
If working inside an existing repository, **inspect its design tokens, Tailwind config, CSS variables, or `DESIGN.md` first**. Existing project identity always overrides generic defaults. Never overwrite an established system with a new aesthetic.

### Step B — Pick 1 Mode + 3 Numeric Dials (`1–10`)
Replace vague adjectives (*"modern, sleek, clean"*) with explicit numbers:

| Intent Mode | Typical Use | `DESIGN_VARIANCE` | `MOTION_INTENSITY` | `VISUAL_DENSITY` |
| :--- | :--- | :---: | :---: | :---: |
| **Operate** | SaaS dashboards, admin tools, billing, IDEs | `2–3` | `2–4` | `7–9` |
| **Persuade** | Product landing pages, launches, pricing | `5–7` | `4–6` | `3–5` |
| **Read** | Docs, articles, changelogs, editorial | `2–4` | `1–2` | `4–5` |
| **Experience** | Portfolios, brand flagships, creative launches | `7–9` | `7–9` | `2–4` |

- **`DESIGN_VARIANCE`:** `1` = strict symmetrical utility grid; `10` = asymmetric editorial composition.
- **`MOTION_INTENSITY`:** `1` = crisp CSS micro-states only; `10` = scroll-scrubbed/shader/physics showcase.
- **`VISUAL_DENSITY`:** `1` = gallery whitespace; `10` = compact high-data ledger.

### Step C — Greenfield `DESIGN.md` Anchor
For greenfield projects, commit upfront to a 1-page token contract:
- **Domain palette:** Named OKLCH neutrals + ONE sharp 10% accent rooted in the product's physical domain (not default indigo or generic cream+terracotta).
- **Typography pairing:** Intentional display + UI font pairing with real contrast (`3x+` hero-to-body jump or clear weight hierarchy).
- **Container discipline:** Border vs. shadow strategy + explicit list of banned tropes for this brand.
- **One signature hook:** Name the single memorable interaction or real live product element above the fold.

---

## 2. The Two-Wave AI Slop Smell Catalog

### Wave 1 Smells (Classic SaaS / Vibe-Coded Autopilot)
| Smell | Fix |
| :--- | :--- |
| `#030712`/`#09090b` dark canvas + `#6366f1` indigo-to-purple radial glow orbs + gradient hero text | Use domain-grounded OKLCH surfaces + crisp single-hue 10% accent; kill decorative glow blobs. |
| Centered pill badge (`✨ Introducing v2.0`) + centered vague H1 + 2 equal buttons + 3 identical rounded cards | Break symmetry: left-aligned literal headline + live product UI/sandbox above the fold; vary layout rhythm across sections. |
| Boxes-inside-boxes (every stat/section wrapped in bordered cards) | **De-Cardify:** group with whitespace, typographic weight, and `1px` hairline dividers. Reserve borders for inputs, interactive cards, and overlays. |
| Floating tinted rounded-square icon tiles (`bg-indigo-500/10 p-2`) above every card title | Delete decorative icons that add no scannability; let typography lead. |
| Colored left/top card accent stripes (`border-l-4 border-purple-500`) on ordinary cards | Reserve colored edge bars strictly for genuine system alerts/callouts. |
| Fake pulsing status dots (`🟢 AI Engine Live`) or `Beta 🚀` pills on static pages | Only render status indicators backed by real live system state. |
| Unicode emojis (`🚀`, `⚙️`, `🧠`, `📈`) as UI navigation or heading icons | Use a single consistent stroke-weight SVG icon set (or omit icons entirely). |
| Identical `opacity: 0, y: 20` fade-up on every single section | Reserve motion for meaningful hierarchy, state transitions, and 1 orchestrated signature moment. |

### Wave 2 Smells ("Anti-Slop" Monoculture Trap)
Banning Wave 1 without domain grounding causes models to converge on a second cliché. Watch out for:
- Defaulting *every* site to warm cream (`#F5F2EB`) + terracotta/rust + *Instrument Serif* + *JetBrains Mono* regardless of industry.
- Spamming ALL-CAPS tracked micro-eyebrows (`01 · HOW IT WORKS`) above every section.
- Slapping `→` arrows onto every single button label.
- Turning friendly consumer tools into cold monochrome brutalist wireframes just to "look anti-AI."

---

## 3. Copy & Data Authenticity Rules

Bad copy exposes AI faster than bad CSS:
1. **Ban Buzzword Bingo:** Cut hollow filler verbs/adjectives (`elevate`, `supercharge`, `transform`, `unlock`, `streamline`, `revolutionize`, `unleash`, `empower`, `seamless`, `frictionless`, `next-gen`, `cutting-edge`, `holistic`).
2. **Write Literal, Product-First Headlines:** State concrete input, concrete output, and exact user. Show real product UI or an interactive demo immediately above the fold.
3. **Zero Fabricated Social Proof:** Never invent fake metrics (`450% ROI`, `99.99% satisfaction`, `Trusted by 50,000+ teams`), fake company logo walls, or synthetic quotes from *"Sarah Chen, VP of Growth at TechCorp"* / *"Alex Rivera"*. Use domain-authentic sample records (real invoice rows, code diffs, realistic timestamps) or clearly marked placeholders.
4. **Tame Punctuation Tics:** Avoid rhythmic em-dash (`—`) overuse in short UI copy and limit middle dots (`·`) to `<=1` per metadata line.

---

## 4. Iterative Refinement Lenses (Post-Draft Critique)

Never ask *"make it look better"* or *"make it less AI."* Run targeted directional passes:
- **`Distill`:** Cut 30% of chrome—strip redundant borders, sub-labels, orphan icon badges, and decorative pills until only essential structure remains.
- **`De-Cardify`:** Flatten nested cards into clean sections separated by `24–48px` whitespace and `1px` hairlines.
- **`Quieter`:** Tone down loud gradients, heavy shadows, competing CTA colors, or busy scroll animations.
- **`Bolder`:** When a draft feels timid and generic, widen typographic scale contrast, sharpen the single 10% accent focal point, or introduce intentional layout asymmetry.

---

## 5. Closed-Loop Verification (Never Trust Text-Only Checklists)

1. **Deterministic Static Scan:** Run the bundled scanner before finishing:
   ```bash
   python3 scripts/slop-scan.py src/
   ```
   Resolve every real smell (buzzwords, fake testimonials/metrics, unapproved purple/indigo glows, `border-l-4` stripes, emoji UI headings, `100vh` traps, missing `prefers-reduced-motion`).
2. **Rendered Visual Check:** Open the built page in a real browser at both **desktop (`1440×900`)** and **mobile (`390×844`)** viewports. Inspect actual spacing, visual rhythm, contrast, dark-mode elevation, empty/loading/error states, and reflow before signing off. *(In long sessions, delegate bulk screenshot inspection to a vision subagent returning text-only findings.)*
