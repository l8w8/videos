# l8w8 - Videos, Benchmarks & Data

**`l8w8 - Local AI to own your data`**

Reproducible local-AI benchmarks, exact runtime flags, pinned checksums, and raw per-task CSV/JSON datasets backing the [`l8w8` YouTube channel (@l8w8ai)](https://www.youtube.com/@l8w8ai).

> **Find these recipes, fixtures, or raw datasets useful?** Star this repo so you catch Episode 4 (`512 GB vs. 256 GB vs. 128 GB`: how much memory local coding agents really need) and future local-AI benchmarks.

- **YouTube:** [youtube.com/@l8w8ai](https://www.youtube.com/@l8w8ai)
- **X:** [x.com/l8w8ai](https://x.com/l8w8ai)
- **Bluesky:** [bsky.app/profile/l8w8.bsky.social](https://bsky.app/profile/l8w8.bsky.social)
- **Reddit:** [reddit.com/u/L8W8](https://www.reddit.com/u/L8W8)
- **Hugging Face:** [huggingface.co/L8W8](https://huggingface.co/L8W8)
- **Contact:** `hello@l8w8.com`

## 10-Second Cheat Sheet: Best Mac Studio M5 Ultra 512 GB Setups (Updated After Ep 003)

| Workload | Winning Setup | Key Measured Result | Full Data |
|---|---|---|---|
| **Local Coding Agents (128K-512K Context)** | DeepSeek V4.1 Flash (`oQ4e-mtp`) on `oMLX 0.8.4` + Native MTP + **Pi** (Low effort for daily speed) | **`8/8`** at 384K & 512K (`5m 56s` cold -> **`7.5s`** cached, **`98.9 tok/s`** warm); `8/8` across 3 seeds & Low/High/Max (`2.1m` Low median) | [Ep 003](2026/003-m5-ultra-coding-agents-512k/) |
| **Everyday All-Rounder & Tools** | DeepSeek V4.1 Flash (`oQ4e-mtp`) on `oMLX` + Native MTP | `78/80` (`60/60` det.), `67.3 tok/s` (+35%), `80.5 tok/s` tools, `77.1 tok/s` @ 64K cache (`2.0 s` warm) | [Ep 002](2026/002-m5-ultra-mtp-engine-updates/) |
| **Fast Coding & 1-4 Concurrent Clients** | GLM 5.3 Flash (`UD-Q6_K_XL`) on `llama.cpp` + `--spec-type draft-mtp` | `48.5 tok/s` (+49%), **`+63%` on JSON agent edits**, `0.58 s` warm @ 64K, `77.8 tok/s` @ 4 clients (`170 GiB` spare) | [Ep 002](2026/002-m5-ultra-mtp-engine-updates/) |
| **Max Writing Quality & Bare-JSON** | Muse Spark Open 816B (`oQ3e` / `UD-IQ2_S`) on `oMLX` or `llama.cpp` | `77-78/80`, `19/20` writing, only `35/35` bare-JSON multi-client winner (Speculation OFF); `7/8` @ 512K with 192 GiB SSD cache | [Ep 001](2026/001-m5-ultra-22-setup-comparison/) |

**6 Practical Rules for Fast Local AI & Coding Agents on Mac Studio M5 Ultra 512 GB:**
1. **Disable automatic session titles in OpenCode (`"agents": {"title": {"disabled": true}}`):** Default title calls re-send the full `100K-155K` initial prompt; disabling them shaved nearly 2 minutes off median DeepSeek task time (`4.8m -> 3.0m`) and nearly 4 minutes off GLM (`9.1m -> 5.2m`).
2. **At 128K-512K context, prompt prefill and cache reuse dominate wall time:** Native MTP doubled warm decode (`45.2 -> 98.9 tok/s` on DeepSeek at 512K), but total session time fell `16%` on original matched tasks and `7.7%` at 512K because reading context took `45-76%` of wall time. Keep prefix caches warm and size SSD cache headroom for large models (`192 GiB` for Muse at 512K).
3. **Skip MTP on DeepSeek Low + strict `json_schema`** (nested-enum whitespace loop; **High + MTP** passed `5/5`, reported in [`jundot/omlx#5710`](https://github.com/jundot/omlx/issues/5710)).
4. **Turn MTP OFF on DeepSeek at 4+ concurrent clients** (peaks at 2 clients; use GLM 5.3 Flash `draft-mtp` for 4 clients). For staggered coding agents, 2 DeepSeek agents finished cleanly (`2/2` in `5m 9s`), while 3- and 4-agent groups each missed one task (`2/3`, `3/4`).
5. **Do not rely on `llama.cpp --spec-type ngram-mod` for JSON-wrapped coding agents** (`79% -> 10.9%` acceptance collapse); use `--spec-type draft-mtp` ([deep-dive write-up](https://l8w8.github.io/videos/json-escaping-prompt-lookup-vs-mtp/)).
6. **Send one short warmup prompt after starting `oMLX` with MTP** (`~62.5 s` cold Metal verifier compile -> `0.3 s` warm).

## Episode Index

| # | Date | Topic | Episode | Video | Data & Charts |
|---|---|---|---|---|---|
| 000 | 2026-11 | Channel Intro | l8w8 - Local AI to own your data (Channel Intro) | [Watch (3:32)](https://youtu.be/IKVjweyGQJQ) | Overview |
| 001 | 2026-11 | Local AI - Apple Silicon | 512GB Mac Studio M5 Ultra: My 22-Setup Local AI Test Run | [Watch (12:24)](https://youtu.be/vF-LUF6kPsE) | [`2026/001-m5-ultra-22-setup-comparison/`](2026/001-m5-ultra-22-setup-comparison/) (`1,760` CSV rows) |
| 002 | 2026-11 | Local AI - Apple Silicon | 512GB Mac Studio M5 Ultra: Making Local AI 63% Faster (DeepSeek & GLM) | [Watch (11:31)](https://youtu.be/cEOhoBGDTeM) | [`2026/002-m5-ultra-mtp-engine-updates/`](2026/002-m5-ultra-mtp-engine-updates/) (`640+` CSV rows) |
| 003 | 2026-12 | Local AI - Coding Agents | Mac Studio M5 Ultra 512GB: Local Coding Agents at 512K Context | [Watch (9:43)](https://youtu.be/Mr9sj51ccoE) | [`2026/003-m5-ultra-coding-agents-512k/`](2026/003-m5-ultra-coding-agents-512k/) (MIT fixture, grading & 38 evidence files) |

## Technical Notes

- [Why 2x Faster Decoding Only Saved 16% on 512K Local Coding Agents](https://l8w8.github.io/videos/local-coding-agents-512k-prefill-trap/)
- [Why JSON Escaping Broke llama.cpp Prompt Lookup (79% to 11%), While Native MTP Hit +63%](https://l8w8.github.io/videos/json-escaping-prompt-lookup-vs-mtp/)

## Repository Structure

Episodes live under permanent `YYYY/NNN-short-slug/` paths so links from YouTube descriptions stay valid as topics expand. Topic grouping is maintained in the index table above.

## Licenses

- **Code & scripts:** [MIT License](LICENSE-CODE)
- **Benchmark data (CSV/JSON), documentation & charts:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-DATA) - feel free to reuse, chart, or cite with attribution to `l8w8` and a link back to this repository.
