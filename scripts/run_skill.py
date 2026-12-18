#!/usr/bin/env python3
"""Python runner and input validator for mob-app-startup-frame-jank."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "083",
  "slug": "mob-app-startup-frame-jank",
  "title": "Eliminating Cold-Start Latency and 60/120fps UI Frame Drops",
  "description": "Profiles and eliminates mobile cold-start bottlenecks, main-thread blocking, and UI frame jank across 60Hz and 120Hz ProMotion/LTPO displays.",
  "category": "Mobile, Desktop & Extensions",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Framework",
      "detail": "Native iOS, Native Android, React Native, or Flutter."
    },
    {
      "field": "Baseline Metrics",
      "detail": "Current cold-start TTID/TTFD, frozen frames %, and slow frames %."
    },
    {
      "field": "Problematic Flows",
      "detail": "Specific screens, lists, or animations exhibiting stutter."
    },
    {
      "field": "Benchmark Devices",
      "detail": "Representative low/mid-tier Android and iOS test devices."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Capture Release-Mode Performance Traces",
      "actions": [
        "Record startup and scroll traces using Xcode Instruments (Time Profiler, SwiftUI), Android Perfetto, or Flutter DevTools.",
        "Identify main-thread stalls exceeding 16ms and quantify cold-start phases (process init, DI, first render)."
      ]
    },
    {
      "stepTitle": "Defer Non-Critical Startup Work",
      "actions": [
        "Lazy-initialize analytics, crash reporting extras, and feature SDKs after the first interactive frame renders.",
        "Enable Baseline Profiles on Android and Hermes bytecode / AOT compilation for faster startup."
      ]
    },
    {
      "stepTitle": "Optimize List Virtualization and Image Decoding",
      "actions": [
        "Replace unvirtualized ScrollViews with FlashList, RecyclerView/LazyColumn with keys, or ListView.builder with itemExtent.",
        "Downsample decoded images to target display pixel dimensions and enable memory/disk caching."
      ]
    },
    {
      "stepTitle": "Offload Animations and Heavy Computation",
      "actions": [
        "Run animations on the UI/render thread (Reanimated worklets, native CoreAnimation, or Compose graphicsLayer).",
        "Move large JSON parsing, crypto, or filtering to background isolates/threads."
      ]
    },
    {
      "stepTitle": "Re-Measure and Gate Regressions",
      "actions": [
        "Re-run Macrobenchmark (Android) or XCTMetric (iOS) in CI to verify TTID and P95 frame times improved.",
        "Set performance budgets in CI to catch startup or frame-time regressions."
      ]
    }
  ],
  "rules": [
    "Frame budget: 16.67 ms (60fps) and 8.33 ms (120fps); any main-thread task > 8ms risks jank on ProMotion/120Hz screens.",
    "Cold-start TTID target: <= 1,000 ms on mid-tier devices; Android Vitals excessive slow cold start threshold is >= 5s.",
    "Image memory footprint = width * height * 4 bytes; always resize to view bounds * devicePixelRatio."
  ],
  "pitfalls": [
    "Benchmarking in Debug mode where JIT/dev-server overhead masks real bottlenecks.",
    "Triggering synchronous read/write on SharedPreferences/AsyncStorage during Application.onCreate or root mount.",
    "Animating layout-triggering properties (width, height, top) instead of GPU transform/opacity layers."
  ],
  "checklist": [
    "Before/after startup and scroll flamegraph comparison from release builds.",
    "Deferred SDK initialization and Baseline Profile / Hermes / AOT configuration.",
    "Virtualized list and downsampled image pipeline fixes.",
    "Documented TTID, TTFD, and P95 frame-time measurements."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
