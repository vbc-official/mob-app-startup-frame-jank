---
name: mob-app-startup-frame-jank
description: >-
  Use when: Reducing Time to Initial Display (TTID) and Time to Full Display (TTFD). Profiles and eliminates mobile cold-start bottlenecks, main-thread blocking, and UI frame jank across 60Hz and 120Hz ProMotion/LTPO displays. Produces: Before/after startup and scroll flamegraph comparison from release builds. | Kích hoạt khi cần: Khắc phục Độ trễ Khởi động Lạnh và Giật Khung hình 60/120fps - Đo đạc và loại bỏ điểm nghẽn khởi động lạnh trên mobile, chặn luồng chính và giật khung hình trên màn hình 60Hz và 120Hz ProMotion/LTPO..
---

# Eliminating Cold-Start Latency and 60/120fps UI Frame Drops (Khắc phục Độ trễ Khởi động Lạnh và Giật Khung hình 60/120fps)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Mobile, Desktop & Extensions | **Repository:** `vbc-official/mob-app-startup-frame-jank`
> **VI Summary:** Đo đạc và loại bỏ điểm nghẽn khởi động lạnh trên mobile, chặn luồng chính và giật khung hình trên màn hình 60Hz và 120Hz ProMotion/LTPO.

## 1. When to Use / Khi nào kích hoạt
- Reducing Time to Initial Display (TTID) and Time to Full Display (TTFD).
- Fixing dropped frames during list scrolling, navigation transitions, or animations.
- Diagnosing excessive JS bridge traffic, shader compilation jank, or layout thrashing.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Keep the main/UI thread free of synchronous disk I/O, JSON parsing, and heavy SDK initialization at launch.
- Target <= 16.6ms per frame on 60Hz displays and <= 8.3ms per frame on 120Hz displays.
- Measure in release/profile builds on mid-tier physical hardware, never in debug mode.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Framework** | Native iOS, Native Android, React Native, or Flutter. |
| **Baseline Metrics** | Current cold-start TTID/TTFD, frozen frames %, and slow frames %. |
| **Problematic Flows** | Specific screens, lists, or animations exhibiting stutter. |
| **Benchmark Devices** | Representative low/mid-tier Android and iOS test devices. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Frame budget: 16.67 ms (60fps) and 8.33 ms (120fps); any main-thread task > 8ms risks jank on ProMotion/120Hz screens.
- Cold-start TTID target: <= 1,000 ms on mid-tier devices; Android Vitals excessive slow cold start threshold is >= 5s.
- Image memory footprint = width * height * 4 bytes; always resize to view bounds * devicePixelRatio.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Benchmarking in Debug mode where JIT/dev-server overhead masks real bottlenecks.
- [!] Triggering synchronous read/write on SharedPreferences/AsyncStorage during Application.onCreate or root mount.
- [!] Animating layout-triggering properties (width, height, top) instead of GPU transform/opacity layers.

### Verification Checklist
- [ ] Before/after startup and scroll flamegraph comparison from release builds.
- [ ] Deferred SDK initialization and Baseline Profile / Hermes / AOT configuration.
- [ ] Virtualized list and downsampled image pipeline fixes.
- [ ] Documented TTID, TTFD, and P95 frame-time measurements.
