# Mobile UX Psychology Laws & Anti-Dark-Pattern Ethics

Small screens, one-handed use, and OS permission dialogs amplify both good UX psychology and manipulative traps.

---

## 1. Mobile Doherty Threshold (Tier 1)

| Latency Window | Mobile Expectation | Engineering Action |
| :--- | :--- | :--- |
| `< 16ms` (1 frame) | Physical touch acknowledgment | Immediate press highlight / `0.97` scale + optional light haptic so tap never feels dead. |
| `< 100ms` | Instant local state change | Optimistic UI toggles, tab switches, drawer start. |
| `100–400ms` | Smooth transition | Preload next screen data on press-in (`onPressIn`), use native stack transitions, avoid premature skeleton flicker. |
| `400ms–1.5s` | Loading structured feed | Geometry-locked skeleton screen (`skeletonizer` / `.redacted`) after `150–250ms` grace window. |
| `> 1.5s` | Genuine async job | Honest step-by-step progress (**Labour Illusion**) + ability to cancel or background. |

---

## 2. Fitts's Law & Thumb Reach Zones (Tier 1)

Most users hold phones one-handed; reachability degrades steeply toward the top corners.

- **Minimum Touch Targets:** **`>= 44×44pt`** (Apple HIG) and **`>= 48×48dp`** (Android Material 3), with `>= 8pt` spacing between adjacent targets to prevent fat-finger misclicks.
- **Invisible Hit-Area Expansion:** Small visual icons (`20–24pt`) MUST expand touch bounds:
  - **RN:** `hitSlop={{ top: 12, bottom: 12, left: 12, right: 12 }}`
  - **Flutter:** `MaterialTapTargetSize.padded` / `ConstrainedBox(minWidth: 48, minHeight: 48)`
  - **SwiftUI:** `.frame(minWidth: 44, minHeight: 44).contentShape(Rectangle())`
- **Thumb Zone Placement:**
  - **Bottom third (Easy):** Primary CTAs, bottom tab bar, checkout pay button, floating action bar, sheet triggers.
  - **Middle third (Comfortable):** Primary scrollable cards, search results, toggles.
  - **Top corners (Hard / Intentional Friction):** Destructive settings, secondary overflow, rarely tapped account controls.

---

## 3. Von Restorff Effect (Tier 1)

On a small phone viewport, visual clutter overwhelms fast. Make **exactly ONE primary action per screen or sheet** visually dominant (filled 10% accent color, bottom thumb zone, full width or bold pill). Demote secondary buttons to tinted/outline/text styles.

---

## 4. Change Blindness on Small Viewports (Tier 2)

When a user taps `"Add to Cart"` on a product card, a silent `+1` badge on the bottom tab bar is easy to miss under their own thumb.

- **Bridge Attention Cleanly:**
  - In-place button morph (`"Add"` -> `"Added ✓"` or `- 1 +` stepper) right where the eye already sits.
  - Subtle spring scale bounce (`1 -> 1.25 -> 1`) + rolling badge digit on the destination tab icon, OR a brief thumbnail arc to the cart tab (skip arc under Reduce Motion).
  - Compact non-blocking toast positioned cleanly above the tab bar (`bottom: tabBarHeight + safeAreaBottom + 12`).

---

## 5. Honest Labour Illusion (Tier 2)

For genuinely slow mobile workflows (verifying ID photo, scanning receipt OCR, computing multi-leg routes, processing payment), show truthful stage transitions (`"Uploading photo…" -> "Checking document…" -> "Verified ✓"`).

- **NEVER fake artificial wait timers** on fast operations to "build perceived value."

---

## 6. Peak-End Rule (Tier 2)

Invest disproportionate craft in:
1. **First-run onboarding win:** Let users experience core app value BEFORE asking for accounts or permissions.
2. **Checkout / Milestone completion:** Crisp checkmark morph + `.success` haptic + optional restrained particle burst + clear order tracking summary.
3. **Offline & Error Recovery:** Never silently drop user input or trap users on a blank white retry screen—preserve local drafts, show clear offline status, and auto-recover when connectivity returns.

---

## 7. Mobile Dark Patterns — Mandatory Refusal Checklist (Tier 1 Anti-Pattern)

Refuse manipulative mobile patterns (many also violate App Store Review Guidelines & Google Play Policies):

| Mobile Dark Pattern | Example to Refuse | Ethical Alternative |
| :--- | :--- | :--- |
| **Permission Ambush** | Firing OS push/location/tracking prompts on first cold launch before value is shown | Show a contextual pre-permission primer right after user intent (e.g., `"Notify me on order updates"`), then trigger OS prompt only if accepted. |
| **Fake Urgency / Resetting Timers** | Flash-sale countdowns that reset on relaunch or fake `"1 left!"` badges | Compute countdowns strictly from server-authoritative expiry timestamps (`endTime - Date.now()`), never client-faked intervals. |
| **Dark Subscription Paywalls** | Hiding price/billing period in 9pt grey text, hiding the `×` close button, or auto-enrolling without clear trial-end terms | Clear total price, billing cadence, visible `>=44pt` close button, and transparent trial reminder. |
| **Confirmshaming & Nag Loops** | `"No, I prefer paying full price"` or nagging for notifications/ratings every app launch | Neutral dismiss (`"Not now"`), honor declines with cooldowns, and use native OS review prompts (`SKStoreReviewController` / Play In-App Review) after genuine positive peaks. |
| **Roach Motel Cancellation** | Easy in-app upgrade, forcing users to email support to cancel | Direct link to OS subscription management or clean in-app self-serve cancel. |
