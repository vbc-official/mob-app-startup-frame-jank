# Eliminating Cold-Start Latency and 60/120fps UI Frame Drops (Khắc phục Độ trễ Khởi động Lạnh và Giật Khung hình 60/120fps)

> **Category / Danh mục:** Mobile, Desktop & Extensions | **Repository:** `vbc-official/mob-app-startup-frame-jank` | **License:** MIT

- **EN:** Profiles and eliminates mobile cold-start bottlenecks, main-thread blocking, and UI frame jank across 60Hz and 120Hz ProMotion/LTPO displays.
- **VI:** **Khắc phục Độ trễ Khởi động Lạnh và Giật Khung hình 60/120fps** - Đo đạc và loại bỏ điểm nghẽn khởi động lạnh trên mobile, chặn luồng chính và giật khung hình trên màn hình 60Hz và 120Hz ProMotion/LTPO.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Eliminating Cold-Start Latency and 60/120fps UI Frame Drops** (**Khắc phục Độ trễ Khởi động Lạnh và Giật Khung hình 60/120fps**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Reducing Time to Initial Display (TTID) and Time to Full Display (TTFD).
- Fixing dropped frames during list scrolling, navigation transitions, or animations.
- Diagnosing excessive JS bridge traffic, shader compilation jank, or layout thrashing.

**Sample Prompts (EN / VI):**
- *"Use `mob-app-startup-frame-jank` to execute Eliminating Cold-Start Latency and 60/120fps UI Frame Drops for my current project."*
- *"Áp dụng skill `mob-app-startup-frame-jank` (Khắc phục Độ trễ Khởi động Lạnh và Giật Khung hình 60/120fps) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Eliminating Cold-Start Latency and 60/120fps UI Frame Drops."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Keep the main/UI thread free of synchronous disk I/O, JSON parsing, and heavy SDK initialization at launch.
- Target <= 16.6ms per frame on 60Hz displays and <= 8.3ms per frame on 120Hz displays.
- Measure in release/profile builds on mid-tier physical hardware, never in debug mode.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Framework** | Native iOS, Native Android, React Native, or Flutter. |
| **Baseline Metrics** | Current cold-start TTID/TTFD, frozen frames %, and slow frames %. |
| **Problematic Flows** | Specific screens, lists, or animations exhibiting stutter. |
| **Benchmark Devices** | Representative low/mid-tier Android and iOS test devices. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Framework": "<Native iOS, Native Android, React Native, or Flu>",
  "Baseline Metrics": "<Current cold-start TTID/TTFD, frozen frames %, a>",
  "Problematic Flows": "<Specific screens, lists, or animations exhibitin>",
  "Benchmark Devices": "<Representative low/mid-tier Android and iOS test>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Capture Release-Mode Performance Traces
  - Record startup and scroll traces using Xcode Instruments (Time Profiler, SwiftUI), Android Perfetto, or Flutter DevTools.
  - Identify main-thread stalls exceeding 16ms and quantify cold-start phases (process init, DI, first render).

### Step 2: Defer Non-Critical Startup Work
  - Lazy-initialize analytics, crash reporting extras, and feature SDKs after the first interactive frame renders.
  - Enable Baseline Profiles on Android and Hermes bytecode / AOT compilation for faster startup.

### Step 3: Optimize List Virtualization and Image Decoding
  - Replace unvirtualized ScrollViews with FlashList, RecyclerView/LazyColumn with keys, or ListView.builder with itemExtent.
  - Downsample decoded images to target display pixel dimensions and enable memory/disk caching.

### Step 4: Offload Animations and Heavy Computation
  - Run animations on the UI/render thread (Reanimated worklets, native CoreAnimation, or Compose graphicsLayer).
  - Move large JSON parsing, crypto, or filtering to background isolates/threads.

### Step 5: Re-Measure and Gate Regressions
  - Re-run Macrobenchmark (Android) or XCTMetric (iOS) in CI to verify TTID and P95 frame times improved.
  - Set performance budgets in CI to catch startup or frame-time regressions.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Frame budget: 16.67 ms (60fps) and 8.33 ms (120fps); any main-thread task > 8ms risks jank on ProMotion/120Hz screens.
- Cold-start TTID target: <= 1,000 ms on mid-tier devices; Android Vitals excessive slow cold start threshold is >= 5s.
- Image memory footprint = width * height * 4 bytes; always resize to view bounds * devicePixelRatio.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Benchmarking in Debug mode where JIT/dev-server overhead masks real bottlenecks.
- [!] Triggering synchronous read/write on SharedPreferences/AsyncStorage during Application.onCreate or root mount.
- [!] Animating layout-triggering properties (width, height, top) instead of GPU transform/opacity layers.

### Verification Checklist
- [ ] Before/after startup and scroll flamegraph comparison from release builds.
- [ ] Deferred SDK initialization and Baseline Profile / Hermes / AOT configuration.
- [ ] Virtualized list and downsampled image pipeline fixes.
- [ ] Documented TTID, TTFD, and P95 frame-time measurements.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/mob-app-startup-frame-jank.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\mob-app-startup-frame-jank` (Windows) or `~/.gemini/config/plugins/mob-app-startup-frame-jank` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/mob-app-startup-frame-jank/` into `.agents/skills/mob-app-startup-frame-jank` or `.claude/skills/mob-app-startup-frame-jank`.

### Repository Layout / Cấu trúc tệp
```text
mob-app-startup-frame-jank/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/mob-app-startup-frame-jank/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
