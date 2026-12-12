#!/usr/bin/env python3
"""Deterministic mobile UI/UX anti-slop static scanner (RN/Expo, Flutter, SwiftUI).

Usage:
  python3 scripts/slop-scan.py <path> [--json]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

EXTENSIONS = {".tsx", ".jsx", ".ts", ".js", ".dart", ".swift"}
IGNORE_DIRS = {"node_modules", ".expo", "build", "dist", ".dart_tool", "Pods", ".git", "android", "ios"}

RULES: list[tuple[str, str, re.Pattern[str], str]] = [
    (
        "buzzword-copy",
        "warn",
        re.compile(
            r"\b(elevate your|supercharge your|revolutionize|unleash the power|seamless(?:ly)?\s+(?:workflow|experience|sync)|frictionless\s+experience|next-gen\s+ai)\b",
            re.I,
        ),
        "AI buzzword copy detected; use crisp, literal mobile UI copy.",
    ),
    (
        "fake-social-proof",
        "warn",
        re.compile(
            r"\b(Sarah Chen|Alex Rivera|Alex Chen|TechCorp|Acme Corp|99\.99%\s+satisfaction|450%\s+ROI)\b",
            re.I,
        ),
        "Synthetic placeholder name or hallucinated metric; replace with realistic domain data.",
    ),
    (
        "disabled-font-scaling",
        "warn",
        re.compile(r"\ballowFontScaling\s*=\s*\{\s*false\s*\}"),
        "allowFontScaling={false} breaks Dynamic Type accessibility; support scaling up to 200% instead.",
    ),
    (
        "js-thread-animation",
        "warn",
        re.compile(r"\buseNativeDriver\s*:\s*false\b"),
        "JS-thread animation drops frames on mobile; migrate to Reanimated 4 UI-thread worklets.",
    ),
    (
        "legacy-rn-swipeable",
        "warn",
        re.compile(r"react-native-gesture-handler/Swipeable\b|<\s*Swipeable\b"),
        "Legacy RNGH Swipeable detected; prefer ReanimatedSwipeable for UI-thread 120Hz performance.",
    ),
    (
        "flutter-mediaquery-of",
        "info",
        re.compile(r"\bMediaQuery\.of\s*\(\s*context\s*\)\.(?:padding|viewInsets|size|disableAnimations)\b"),
        "Prefer granular MediaQuery.paddingOf / viewInsetsOf / disableAnimationsOf(context) to avoid full-tree rebuilds.",
    ),
    (
        "heavy-blurry-shadow",
        "info",
        re.compile(r"\b(?:elevation\s*:\s*(?:[6-9]|[1-9]\d)|shadowRadius\s*:\s*(?:1[4-9]|[2-9]\d))\b"),
        "Heavy blurry card drop shadow looks web-like on mobile; prefer 0.5pt/1dp hairlines, iOS materials, or M3 tonal surfaces.",
    ),
    (
        "emoji-ui-icon",
        "warn",
        re.compile(r"""(?:Text\s*\(\s*['"]|<(?:Text|Button)[^>]*>\s*)[✨🚀🔥⚡🧠📈⚙️🟢]"""),
        "Emoji used as mobile UI icon; use SF Symbols, Material Symbols, or a single consistent SVG icon set.",
    ),
]

ANIMATION_RE = re.compile(
    r"(useAnimatedStyle|withSpring|withTiming|AnimationController|AnimatedContainer|\.animation\(|withAnimation|flutter_animate)"
)
REDUCED_MOTION_RE = re.compile(
    r"(useReducedMotion|isReduceMotionEnabled|disableAnimationsOf|accessibilityReduceMotion|isReduceMotionEnabled)"
)


def scan_path(target: pathlib.Path) -> dict:
    findings: list[dict] = []
    files = [target] if target.is_file() else sorted(
        p for p in target.rglob("*")
        if p.is_file()
        and p.suffix.lower() in EXTENSIONS
        and not any(part in IGNORE_DIRS for part in p.parts)
    )

    has_animation = False
    has_reduced_motion = False

    for path in files:
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        if ANIMATION_RE.search(text):
            has_animation = True
        if REDUCED_MOTION_RE.search(text):
            has_reduced_motion = True

        for lineno, line in enumerate(text.splitlines(), start=1):
            for rule_id, severity, pattern, hint in RULES:
                if pattern.search(line):
                    findings.append({
                        "rule": rule_id,
                        "severity": severity,
                        "file": str(path),
                        "line": lineno,
                        "snippet": line.strip()[:120],
                        "hint": hint,
                    })

    if has_animation and not has_reduced_motion:
        findings.append({
            "rule": "missing-reduce-motion",
            "severity": "warn",
            "file": str(target),
            "line": 0,
            "snippet": "",
            "hint": "Animations detected with zero Reduce Motion checks (useReducedMotion / disableAnimationsOf / accessibilityReduceMotion).",
        })

    return {"scanned_files": len(files), "finding_count": len(findings), "findings": findings}


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan mobile UI code (RN/Flutter/SwiftUI) for AI slop and ergonomics traps.")
    parser.add_argument("target", help="File or directory to scan")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args()

    target = pathlib.Path(args.target)
    if not target.exists():
        print(f"Error: path not found: {target}", file=sys.stderr)
        return 2

    result = scan_path(target)
    if args.as_json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Scanned {result['scanned_files']} file(s): {result['finding_count']} finding(s)")
        for f in result["findings"]:
            loc = f"{f['file']}:{f['line']}" if f["line"] else f["file"]
            print(f"[{f['severity'].upper()}] {f['rule']} at {loc}")
            if f["snippet"]:
                print(f"  > {f['snippet']}")
            print(f"  Fix: {f['hint']}")

    return 1 if any(f["severity"] == "warn" for f in result["findings"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
