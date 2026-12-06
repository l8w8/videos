# Episode 004 Viewer Guide: 128 GB vs. 256 GB vs. 512 GB Local AI (Mac Studio vs. Strix Halo)

`l8w8 - Local AI to own your data`

This guide summarizes the hardware tiers, fairness controls, runtime settings, and practical caveats behind Episode 004. Every task ran offline inside the same isolated Linux sandbox and **Pi 1.6.1** coding-agent harness from [Episode 003](../003-m5-ultra-coding-agents-512k/) with fixed seed `42` and hidden acceptance tests.

## 1. Hardware Tiers and 2 TB Storage Pricing (Dec 2026)

All memory figures below use binary RAM gigabytes (`1 GB = 1024^3 bytes`, matching Apple, AMD, and JEDEC RAM specs). Pricing reflects matched **2 TB NVMe / SSD** configurations as of December 2026:

| Tier | Hardware | Street Price (US, 2 TB SSD) | Europe incl. VAT (2 TB SSD) | Memory Bandwidth | Usable RAM |
|---|---|---:|---:|---:|---:|
| **512 GB Baseline (Ep 3)** | Mac Studio M5 Ultra (36c CPU / 80c GPU) | `~$22,800` (`$22,799`) | `€25,600` | `1.2 TB/s` | `486.4 GB` |
| **256 GB Mac Cap** | Mac Studio M5 Ultra (36c CPU / 80c GPU, strict cap) | `~$11,300` (`$11,299`) | `€13,000` (`€12,979` UVP) | `1.2 TB/s` | `240 GB` wired cap (`<= 236 GB` gate) |
| **256 GB Cluster** | 2x MinisForum MS-S1 MAX (Ryzen AI Max+ 395, Fedora 45) | `~$8,000` (`2x $3,959`) | `€8,600` (`2x €4,300`) | `2x 256 GB/s` | `248 GB` (`124 GB/node`) |
| **128 GB Solo** | 1x MinisForum MS-S1 MAX (Ryzen AI Max+ 395, Fedora 45) | `~$4,000` (`$3,959`) | `€4,300` | `256 GB/s` | `124 GB` |

## 2. How the 256 GB Mac Memory Cap Was Enforced

I did not buy a separate 256 GB Mac Studio for this test. Instead, I enforced a strict hardware-equivalent memory envelope on my 512 GB Mac Studio M5 Ultra (identical 36-core CPU, 80-core GPU, and `1.2 TB/s` unified memory bus):

1. Set the macOS GPU wired memory limit to `240 GB` (`sysctl iogpu.wired_limit_mb=245760`).
2. Sampled process RSS, physical footprint, lifetime peak physical footprint, and `vm.swapusage` every 3 seconds across every run.
3. Enforced a hard pass/fail gate at `<= 236 GB` peak process memory and **zero swap growth**.
4. Across all Mac 256 GB runs, observed peak memory stayed at **`234.2 GB`** (`251,476,328,448` bytes) with **`0` swap**.

Exact per-run readbacks are logged in [`evidence/memory-audit.csv`](evidence/memory-audit.csv).

## 3. Which Models Fit Each Tier Best

- **1x Strix Halo 128 GB Solo:** Keep models 100% resident in the `124 GB` Linux memory pool (configured via `amdgpu.gttsize` and `ttm.pages_limit`):
  - **Inkling 2 Mini (`UD-Q4_K_XL`) on AMD Loom 0.3.0 + DSpark:** **`7/8`** clean solves in a **`4.6m`** median (`72.9 GB` peak RAM, `50.6 tok/s`, `97.6s` cold 128K wait, **`0.7s`** median cached Pi follow-up at `99.8%` reuse). Note: the synthetic API context ladder recorded `117.8s` on Inkling due to a 4,096-token cache cap in the synthetic template, whereas 87 real Pi turns at 101K-179K context hit `99.8%` cache reuse and `0.7s` follow-ups.
  - **Qwen 3.8 Flash Next v2 on Halogen 0.20.7 + MTP:** **`6/8`** clean solves in a **`3.2m`** median (`34.6 GB` peak RAM, **`95.1 tok/s`**, `73.3s` cold 128K wait, **`0.4s`** median cached Pi follow-up at `99.9%` reuse).
- **2x Strix Halo 256 GB Cluster:**
  - **DeepSeek V4.1 Flash 1017 (`Q2`) on DS4-TP ROCm 10:** The only non-512 GB setup to hit **`8/8`** (`20.7m` median, `86.2 GB/node` peak, `16.3 tok/s`).
  - **GLM 5.3 Flash (`UD-IQ4_XS`) on `llama.cpp b12973` ROCm RPC:** `6/8` (`26.1m` median, `78.8 GB/node` peak).
- **Mac Studio M5 Ultra 256 GB Cap:**
  - **DeepSeek V4.1 Flash 1017 (`oQ2e-mtp`) on `oMLX 0.8.5`:** `6/8` in **`2.5m`** median (`188.8 tok/s` peak decode, `234.2 GB` peak RAM, `0` swap).
  - **GLM 5.3 Flash (`UD-IQ4_XS`) on `llama.cpp b12973` Metal:** `6/8` in **`5.2m`** median (`156.5 GB` peak RAM).

## 4. Matched-Weight Silicon Physics (128K Cold Read vs. Warm Decode)

Using identical verified GGUF checkpoints isolates raw silicon speed:

- **GLM 5.3 Flash (`UD-IQ4_XS`, 256 GB class):** Cold 128K prompt reading took **`4m 18s`** (`258.2s`) on M5 Ultra vs. **`25m 19s`** (`1,519.0s`) on the dual Strix Halo cluster (**5.9x faster**); warm decode ran at **`68.3 tok/s`** vs. **`13.4 tok/s`** (**5.1x faster**).
- **Qwen 3.8 Flash Next (`UD-IQ4_XS`, 128 GB class):** Cold 128K prompt reading took **`1m 52s`** (`112.4s`) on M5 Ultra vs. **`8m 03s`** (`483.4s`) on one Strix Halo (**4.3x faster**); warm decode ran at **`89.5 tok/s`** vs. **`29.2 tok/s`** (**3.1x faster**).

Apple's `1.2 TB/s` bus and GPU neural accelerators pull furthest ahead on cold repository ingestion, not only token decode.

## 5. SSD Expert Streaming Reality Check

On a single 128 GB Strix Halo streaming 550B DeepSeek V4.1 Flash `Q2` experts off NVMe (`90.9 GB` resident):
- Cold 128K first token stretched from **`8m 03s`** (resident across 2 boxes) to **`53m 00s`** (NVMe streaming).
- Task decode dropped to **`5.7 tok/s`**.
- Clean solves took a **`79.4m`** median across `3/4` tasks, while the 4th task hit the `90m` safety cap.

NVMe streaming proves a 550B model can boot on 128 GB, but resident 128 GB models (Inkling 2 Mini or Qwen 3.8) are far more practical for interactive coding agents.

## 6. Interconnect (10 GbE vs. USB4 v2) and Parallel Agents

- **Direct 10 GbE:** `13.3 Gb/s` aggregate bidirectional (`20 Gb/s` full-duplex theory), `0` iperf3 retransmits, `8m 03s` cold 128K wait, `16.4 tok/s` decode. Stable default.
- **Direct Rear USB4 v2 (`80 Gb/s` link, `160 Gb/s` full-duplex theory):** Unpaced transfers triggered RX interface errors on the MS-S1 MAX hardware. Pacing to `8 Gb/s` per direction held **`15.3 Gb/s`** aggregate; an initial un-warmed ladder hit a tensor-parallel sync timeout, while a warmed retry completed cleanly with zero added interface errors and cut cold 128K wait by **11.5%** (`8m 03s -> 7m 07s`).
- **Two parallel coding agents (all `2/2` solved):**
  - `1x` M5 Ultra 256 GB (2 staggered agents): **`3m 24s`**
  - `2x` Independent Strix Halo 128 GB (1 Inkling agent per box, zero network traffic): **`4m 26s`**
  - `2x` Clustered Strix Halo 256 GB (single-slot DeepSeek cluster, serialized): **`32m 15s`**

## 7. Power, Acoustics, and Energy per Solved Task

Power numbers use native platform sensors (`powermetrics` CPU + GPU + ANE package sensors on macOS; `amdgpu hwmon power1_input` APU/platform sensors on Linux) and include energy from failed or capped attempts in `Wh/solve`:

- **M5 Ultra 256 GB Cap:** `1.4 W` idle, `91.2 W` load, **`5.3 Wh/solve`** on DeepSeek (`14.1 Wh` on GLM), near-silent single box.
- **1x Strix Halo 128 GB:** `16.2 W` idle, `99.8 W` load, **`9.5 Wh/solve`** on Inkling (`8.4 Wh` on Qwen), quiet single box.
- **2x Strix Halo 256 GB Cluster:** `26.0 W` idle, `192.0 W` combined load (`~96 W/box`), **`78.8 Wh/solve`** on DeepSeek (`118.1 Wh` on GLM), two boxes running fans under sustained 20+ minute load.

Note: No dB meter or fan-RPM logs were recorded; acoustic notes reflect desk observation and measured per-node sustained wattage.
