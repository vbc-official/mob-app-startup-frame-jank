import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
