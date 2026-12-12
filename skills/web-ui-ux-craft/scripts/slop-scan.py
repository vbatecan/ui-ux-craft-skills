#!/usr/bin/env python3
"""Deterministic web UI/UX anti-slop static scanner (zero external dependencies).

Usage:
  python3 scripts/slop-scan.py <path> [--json]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

EXTENSIONS = {".tsx", ".jsx", ".ts", ".js", ".vue", ".svelte", ".html", ".css", ".scss"}
IGNORE_DIRS = {"node_modules", ".next", ".nuxt", ".svelte-kit", "dist", "build", ".git", "coverage"}

RULES: list[tuple[str, str, re.Pattern[str], str]] = [
    (
        "buzzword-copy",
        "warn",
        re.compile(
            r"\b(elevate your|supercharge your|revolutionize|unleash the power|seamless(?:ly)?\s+(?:workflow|experience|integration)|frictionless\s+experience|next-gen\s+ai)\b",
            re.I,
        ),
        "AI buzzword copy detected; replace with concrete, literal product copy.",
    ),
    (
        "fake-social-proof",
        "warn",
        re.compile(
            r"\b(Sarah Chen|Alex Rivera|Alex Chen|TechCorp|Acme Corp|99\.99%\s+satisfaction|450%\s+ROI|Trusted by 50,000\+ teams)\b",
            re.I,
        ),
        "Synthetic placeholder name or hallucinated metric; use authentic domain data or real proof.",
    ),
    (
        "indigo-purple-gradient",
        "warn",
        re.compile(
            r"(from-(?:indigo|purple|violet)-[456]00[^\n\"']*to-(?:purple|pink|indigo|blue|cyan)-[456]00|bg-clip-text[^\n\"']*(?:indigo|purple|violet))",
            re.I,
        ),
        "Wave 1 indigo/purple gradient cliché; verify this matches explicit brand tokens in DESIGN.md.",
    ),
    (
        "colored-card-stripe",
        "info",
        re.compile(r"\bborder-[lt]-4\s+border-(?:indigo|purple|violet|blue|pink)-\d{3}\b"),
        "Colored left/top card accent stripe; reserve strictly for genuine alerts/callouts.",
    ),
    (
        "sparkle-badge-or-emoji-ui",
        "warn",
        re.compile(r"(?:<(?:h[1-6]|button|a|span)[^>]*>\s*[✨🚀🔥⚡🧠📈⚙️🟢])|(?:Introducing v\d+\.\d+\s*✨)"),
        "Emoji/sparkle used as UI icon or decorative pill; use consistent SVG icons or remove.",
    ),
    (
        "static-100vh",
        "warn",
        re.compile(r"\b(?:h-screen|min-h-screen|100vh)\b"),
        "Static 100vh/h-screen can clip behind mobile browser toolbars; prefer 100dvh / min-h-dvh / h-dvh.",
    ),
    (
        "numbered-eyebrow",
        "info",
        re.compile(r"\b0[1-9]\s*[·•/]\s*[A-Z][A-Z\s]{3,}\b"),
        "Wave 2 numbered ALL-CAPS eyebrow cliché; confirm intentional editorial direction.",
    ),
]

ANIMATION_RE = re.compile(r"(@keyframes|animate-|framer-motion|from\s+['\"]motion|gsap\.|startViewTransition)")
REDUCED_MOTION_RE = re.compile(r"(prefers-reduced-motion|motion-reduce:|reducedMotion|prefersReducedMotion)")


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
            "rule": "missing-reduced-motion",
            "severity": "warn",
            "file": str(target),
            "line": 0,
            "snippet": "",
            "hint": "Animations detected with zero prefers-reduced-motion / motion-reduce / reducedMotion handling in scanned files.",
        })

    return {"scanned_files": len(files), "finding_count": len(findings), "findings": findings}


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan web UI code for AI slop smells and motion/viewport traps.")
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
