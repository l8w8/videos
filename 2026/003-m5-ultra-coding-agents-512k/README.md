# 003 - Mac Studio M5 Ultra 512GB: Local Coding Agents at 512K Context

Companion dataset, reproduction fixture, and turn-level measurements for Episode 003 on [`l8w8` (@l8w8ai)](https://www.youtube.com/@l8w8ai) **[Watch the video on YouTube (9:43)](https://youtu.be/Mr9sj51ccoE)** *(earlier episodes: [Episode 001 (22 setups)](../001-m5-ultra-22-setup-comparison/) · [Watch Ep 001](https://youtu.be/vF-LUF6kPsE) | [Episode 002 (+63% Native MTP)](../002-m5-ultra-mtp-engine-updates/) · [Watch Ep 002](https://youtu.be/cEOhoBGDTeM))*.

`l8w8 - Local AI to own your data`

[![Mac Studio M5 Ultra 512GB: Local Coding Agents at 512K Context](charts/thumbnail-youtube.png)](https://youtu.be/Mr9sj51ccoE)

Eight multi-file coding tasks on **Waypoint**, a synthetic Python and TypeScript repository. A clean solve required passing the visible tests, held-out grading tests, and any task-specific checks.

Read the **[Viewer guide](viewer-guide.md)** for what to run, cache, and measure (including power, thermals, and compaction timings).

## Key Charts

| First Token at 384K and 512K (Cold vs. Cached) | Coding Tasks Solved at 384K and 512K |
|---|---|
| ![The First Token at 384K and 512K](charts/chart-s06-384k-512k-first-token.png) | ![How Many Jobs Did the Agents Finish at 384K and 512K](charts/chart-s07-384k-512k-coding-solves.png) |

| Why 2x Faster Typing With MTP Saves Only 16% of Session Time | Pi vs. OpenCode vs. DeepSeek Harness + OpenCode Config Tip |
|---|---|
| ![Where Session Time Goes](charts/chart-s04-session-time-breakdown.png) | ![Coding Agents and Their Harnesses](charts/chart-s08-harnesses-opencode-tip.png) |

| Manual Compaction Pause at 301K Tokens | Parallel Agents (c2-c4) & Reasoning Effort (Low/High/Max) |
|---|---|
| ![How Long Does Compaction Take](charts/chart-s05-compaction-cost.png) | ![Parallel Agents and Reasoning Effort](charts/chart-s09-parallel-and-effort.png) |

## Results

The 384K and 512K tests started with exactly 393,216 or 524,288 prompt tokens and zero cached tokens in native usage. Each of five configurations ran three six-turn controlled ladders, including a 256K anchor. The three primary recipes also ran eight frozen Pi tasks at each larger size, with matched four-task MTP-off controls for DeepSeek and GLM.

| Primary model (in Pi) | 384K clean solves / median session | 512K clean solves / median session | 512K cold first token | 512K median cached follow-up | 512K warm decode (MTP ON) | Largest prompt from 512K start |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DeepSeek V4.1 Flash (`oMLX 0.8.4` + Native MTP) | **8/8** · 6m 33s | **8/8** · 8m 30s | **5m 56s** | **7.5s** | **98.9 tok/s** | 567,496 |
| GLM 5.3 Flash (`llama.cpp b12774` + Native MTP) | 7/8 · 16m 54s | 6/8 · 21m 51s | 19m 52s | 9.6s | 47.1 tok/s | 532,687 |
| Muse Spark Open 816B (`oMLX 0.8.4`, no MTP) | 6/8 · 28m 14s | 7/8 · 39m 15s | 21m 27s | 21.0s | 12.3 tok/s | 582,983 |

The benchmark-only oMLX listener used the aggressive guard. Muse used a 192 GiB SSD prefix cache. Context counts included the Pi system prompt and tools. One generated GLM MTP-off test hung and reached the two-hour task limit. The export records nine earlier attempts excluded because the GLM listener returned HTTP 501 before calibration. The final GLM measurements used the same pinned runtime with a benchmark-only slot-save path to enable cache erase.

[384K/512K summary](evidence/long-context-summary.json) · [Task outcomes](evidence/long-context-tasks.csv) · [Per-turn measurements](evidence/long-context-turns.csv)

### Original-Context Model, Harness, Effort, and Concurrency Results

- **Tuned Pi model comparison (~100K-165K original tasks):** DeepSeek V4.1 Flash `8/8` (`2.8m` median), GLM 5.3 Flash `7/8` (`5.5m` median), and Muse Spark Open 816B `6/8` (`13.4m` median).
- **Matched eight-task DeepSeek harness comparison:** Pi `8/8` (`2.8m`), tuned OpenCode `7/8` (`3.1m`, down from `4.8m` before disabling background title calls with `"agents": {"title": {"disabled": true}}`), and DeepSeek Harness (`dsh`) `7/8` (`3.8m`, zero tool errors).
- **Repeatability replay (High effort, aggressive guard):** DeepSeek with Pi solved `8/8` on each of seeds `42`, `43`, and `44` (`3.4m`, `2.9m`, and `3.0m` medians).
- **Reasoning effort at seed 42:** Low, High, and Max each solved `8/8`, with median task wall times rising from `128.1s` (`2.1m`) at Low to `203.0s` (`3.4m`) at High and `277.4s` (`4.6m`) at Max.
- **Staggered parallel agents:** Two staggered DeepSeek agents solved both tasks in `308.5s` (`5m 9s`) versus `331.1s` (`5m 31s`) sequentially. The separate three- and four-agent groups solved `2/3` and `3/4`; their matched sequential references solved every task, so group wall times do not establish clean-solve speedups.

## Files in This Folder

- [Viewer guide](viewer-guide.md) - Concise breakdown of model picks, MTP impact, compaction pause (`10m 6s` + `81s`), harness comparison, and power/thermal telemetry.
- [Waypoint fixture](fixture/) and [task definitions](tasks.json) - Start each task in a fresh copy. The starting fixture has intentional failures.
- [Held-out grading tests](grading/) - Keep these outside the agent workspace and apply them after the session.
- [Pinned runtime builds, checksums, and model-arm labels](runtime-inventory.json).
- [Runtime and model settings](run-settings.json) - Replace path placeholders with the installed model and state directories. The repeatability, effort, and three- and four-agent replay used the recorded aggressive-guard recipe.
- [Replay task measurements](evidence/overnight-20261129-tasks.csv) and [turn measurements](evidence/overnight-20261129-turns.csv) - Use the other evidence CSVs under [`evidence/`](evidence/) for the model, harness, context, compaction, and two-agent comparisons.

The original evaluation used an isolated Linux Podman worker, Python 3.13, pytest 8.4.2, Node 24, TypeScript 5.9.3, Pi 1.6.1, OpenCode 2.0.25, and DeepSeek Harness 0.2.2-rc.5 as applicable. Inference ran locally on oMLX 0.8.4 or llama.cpp b12774. Context growth includes the harness's system instructions and tool schemas. The CSVs identify the measurement conditions and task outcomes.

## Licenses

- **Waypoint fixture and grading code:** [MIT License](fixture/LICENSE) (see also repository [`LICENSE-CODE`](../../LICENSE-CODE)).
- **Benchmark data (CSV/JSON), charts, and documentation:** [CC BY 4.0](../../LICENSE-DATA) ([full deed](https://creativecommons.org/licenses/by/4.0/)). Please credit `l8w8` and link back to this folder when reusing or charting these results.
