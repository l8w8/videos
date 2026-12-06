# 004 - 128GB vs 256GB vs 512GB Local AI: Mac Studio vs Strix Halo

Companion dataset, memory-cap receipts, and turn-level measurements for Episode 004 on [`l8w8` (@l8w8ai)](https://www.youtube.com/@l8w8ai) **[Launching on @l8w8ai (13:04)](https://www.youtube.com/@l8w8ai)** *(earlier episodes: [Episode 001 (22 setups)](../001-m5-ultra-22-setup-comparison/) · [Watch Ep 001](https://youtu.be/vF-LUF6kPsE) | [Episode 002 (+63% Native MTP)](../002-m5-ultra-mtp-engine-updates/) · [Watch Ep 002](https://youtu.be/cEOhoBGDTeM) | [Episode 003 (512K Coding Agents)](../003-m5-ultra-coding-agents-512k/) · [Watch Ep 003](https://youtu.be/Mr9sj51ccoE))*.

`l8w8 - Local AI to own your data`

[![128GB vs 256GB vs 512GB Local AI: Mac Studio vs Strix Halo](charts/thumbnail-youtube.png)](https://www.youtube.com/@l8w8ai)

Do you really need a `$22,800` (`€25,600` incl. VAT in Europe, 2 TB SSD) Mac Studio M5 Ultra 512 GB for local coding agents? I ran the exact same **8 offline Python and TypeScript multi-file tasks** on the MIT Waypoint repository from [Episode 003](../003-m5-ultra-coding-agents-512k/) (Pi 1.6.1 harness, fixed seed `42`, hidden acceptance tests) across three lower-cost hardware tiers:
- **1x AMD Strix Halo 128 GB Solo** (MinisForum MS-S1 MAX, 2 TB NVMe, `~$4,000` / `€4,300` incl. VAT)
- **2x AMD Strix Halo 256 GB Cluster** (2x MinisForum MS-S1 MAX, `~$8,000`, direct 10 GbE & rear USB4 v2)
- **Mac Studio M5 Ultra 256 GB Cap** (36-core CPU / 80-core GPU / 2 TB NVMe tier `~$11,300` / `€13,000` incl. VAT, tested via strict verified `240 GB` wired cap on my 512 GB M5 Ultra: `234.2 GB` peak footprint, `0` swap)

Read the **[Viewer guide](viewer-guide.md)** for full hardware specs, memory-cap verification, interconnect setup, and power telemetry notes.

## Key Charts

| Best-on-Tier Coding Showdown (8 Offline Pi Tasks) | Same Model, Different Silicon (128K Cold Read & Decode) |
|---|---|
| ![Best-on-Tier Coding Showdown](charts/chart-s03-best-on-tier-showdown.png) | ![Same Model, Different Silicon](charts/chart-s04-same-model-physics.png) |

| Can 128 GB Stream 550B DeepSeek Off SSD? | 128 GB Solo: Qwen 3.8 vs. Inkling 2 Mini on AMD Loom |
|---|---|
| ![SSD Streaming Myth-Buster](charts/chart-s05-ssd-streaming-mythbuster.png) | ![128 GB Solo Qwen vs Inkling](charts/chart-s06-solo-128gb-qwen-vs-inkling.png) |

| The Cluster Tax: 10 GbE vs. USB4 v2 & 2 Parallel Agents | Price, Power, Noise and Energy per Solved Task |
|---|---|
| ![Cluster Tax and Parallel Agents](charts/chart-s07-cluster-tax-usb4-parallel.png) | ![Price Power Noise Energy](charts/chart-s08-price-power-energy.png) |

## Results Summary

### 1. Best-on-Tier Coding Showdown (8 Offline Pi Tasks, Seed 42)

| Hardware Tier | Model & Runtime | Clean Solves | Median Task Time | Peak RAM |
|---|---|---:|---:|---:|
| M5 Ultra 512 GB (Ep 3 Ref) | DeepSeek V4.1 Flash (`oQ4e + MTP`, `oMLX 0.8.4`) | **8/8** | **2.8m** | 419.0 GB |
| **M5 Ultra 256 GB Cap** | DeepSeek V4.1 Flash (`oQ2e-mtp`, `oMLX 0.8.5`) | 6/8 | **2.5m** | 234.2 GB |
| **M5 Ultra 256 GB Cap** | GLM 5.3 Flash (`UD-IQ4_XS`, `llama.cpp b12973` Metal) | 6/8 | 5.2m | 156.5 GB |
| **2x Strix Halo 256 GB Cluster** | DeepSeek V4.1 Flash (`Q2`, `DS4-TP ROCm 10`) | **8/8** | 20.7m | 86.2 GB/node |
| **2x Strix Halo 256 GB Cluster** | GLM 5.3 Flash (`UD-IQ4_XS`, `llama.cpp b12973` ROCm RPC) | 6/8 | 26.1m | 78.8 GB/node |
| **1x Strix Halo 128 GB Solo** | Inkling 2 Mini (`UD-Q4_K_XL`, `AMD Loom 0.3.0 + DSpark`) | **7/8** | 4.6m | 72.9 GB |
| **1x Strix Halo 128 GB Solo** | Qwen 3.8 Flash Next v2 (`Halogen 0.20.7 + MTP`) | 6/8 | 3.2m | 34.6 GB |

### 2. Matched-Weight Silicon Physics (Identical GGUFs, 128K Cold Prompt)

| Matched Model | Hardware | Cold 128K Wait | Warm Decode |
|---|---|---:|---:|
| GLM 5.3 Flash (`UD-IQ4_XS`, 256 GB class) | M5 Ultra 256 GB Cap | **4m 18s** (`258.2s`) | **68.3 tok/s** |
| GLM 5.3 Flash (`UD-IQ4_XS`, 256 GB class) | 2x Strix Halo 256 GB Cluster | 25m 19s (`1,519.0s`) | 13.4 tok/s |
| Qwen 3.8 Flash Next (`UD-IQ4_XS`, 128 GB class) | M5 Ultra 256 GB Cap | **1m 52s** (`112.4s`) | **89.5 tok/s** |
| Qwen 3.8 Flash Next (`UD-IQ4_XS`, 128 GB class) | 1x Strix Halo 128 GB Solo | 8m 03s (`483.4s`) | 29.2 tok/s |

### 3. SSD Expert Streaming, Interconnect, Parallel Agents & Power

- **550B DeepSeek SSD streaming (4 matched tasks):** Resident 2x Strix Halo (`Q2`) solved `4/4` in `17.7m` median (`8m 03s` cold 128K, `16.3 tok/s`); single-box 128 GB NVMe streaming solved `3/4` in **`79.4m`** median (`53m 00s` cold 128K, `5.7 tok/s`, 4th task hit the `90m` safety cap); M5 Ultra 256 GB cap (`oQ2e-mtp`) finished cold 128K in `26.5s` and solved `2/4` in `2.4m` (`90.1 tok/s`).
- **Interconnect (2x MS-S1 MAX):** Direct 10 GbE held `13.3 Gb/s` aggregate (`0` retransmits, `8m 03s` cold 128K). Unpaced rear USB4 v2 threw RX errors; pacing to `8 Gb/s` per direction held `15.3 Gb/s` cleanly and cut cold 128K wait by `11.5%` (`8m 03s -> 7m 07s`) on a warmed retry.
- **Two parallel coding agents (`2/2` solved on all 3 setups):** M5 Ultra 256 GB (staggered) **`3m 24s`**, 2x Independent Strix Halo 128 GB (Inkling, 1 per box) **`4m 26s`**, 2x Clustered Strix Halo 256 GB (single-slot DeepSeek, serialized) **`32m 15s`**.
- **Energy per solved task (native platform/package sensors, including failed/capped runs):** M5 Ultra 256 GB Cap **`5.3 Wh`** (`1.4 W` idle / `91.2 W` load, DeepSeek; `14.1 Wh` GLM), 1x Strix Halo 128 GB **`9.5 Wh`** (`16.2 W` idle / `99.8 W` load, Inkling; `8.4 Wh` Qwen), 2x Strix Halo Cluster **`78.8 Wh`** (`26.0 W` idle / `192.0 W` load, DeepSeek; `118.1 Wh` GLM).

## Files in This Folder

- [Viewer guide](viewer-guide.md) - Full hardware specs, memory-cap receipts summary, interconnect notes, and power caveats.
- [All 66 task results (`t3-agent-summary.csv`)](evidence/t3-agent-summary.csv) and [per-turn metrics (`t3-agent-turns.csv`)](evidence/t3-agent-turns.csv).
- [128K context ladder (`t2-context-ladder.csv`)](evidence/t2-context-ladder.csv), [memory-cap audit (`memory-audit.csv`)](evidence/memory-audit.csv), [two-agent timings (`t5-parallel-summary.csv`)](evidence/t5-parallel-summary.csv), [interconnect & power (`t6-interconnect-and-power.csv`)](evidence/t6-interconnect-and-power.csv), and [consolidated metrics JSON (`summary-metrics.json`)](evidence/summary-metrics.json).
- [Pinned runtime builds & SHA-256 inventory (`runtime-inventory.json`)](runtime-inventory.json).
- **MIT Waypoint codebase & held-out grading suite:** Shared unchanged from [Episode 003 (`fixture/`, `grading/`, `tasks.json`)](../003-m5-ultra-coding-agents-512k/).

## Honest Limits

The 256 GB Mac Studio numbers were measured on my 512 GB Mac Studio M5 Ultra under a verified `240 GB` wired RAM cap (`sysctl iogpu.wired_limit_mb=245760`, hard `<= 236 GB` process footprint/RSS gate, peak observed `234.2 GB`, zero swap), rather than a separate 256 GB hardware unit. Every setup ran at fixed seed `42`.

## Licenses

- **Code, fixture & grading suite:** [MIT License](../../LICENSE-CODE)
- **Benchmark data (CSV/JSON), charts & documentation:** [CC BY 4.0](../../LICENSE-DATA) ([full deed](https://creativecommons.org/licenses/by/4.0/)). Please credit `l8w8` and link back to this folder when reusing or charting these results.
