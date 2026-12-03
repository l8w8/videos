# What a 512 GB Mac Studio can do with local coding agents

The tests use a single Mac Studio M5 Ultra with 512 GB of unified memory, three open-weight checkpoints, and the same eight multi-file jobs in Pi on a synthetic Python and TypeScript repository. A clean solve required passing visible tests, held-out tests and any task-specific checks. The three primary recipes each ran the full panel at both starting sizes. Session medians include every valid run, including failed jobs.

| Primary model | 384K clean solves / median session | 512K clean solves / median session | 512K cold / cached follow-up wait | Largest prompt from a 512K start |
| --- | ---: | ---: | ---: | ---: |
| DeepSeek V4.1 Flash + native MTP | 8/8 · 6m 33s | 8/8 · 8m 30s | 5m 56s / 7.5s | 567,496 |
| GLM 5.3 Flash + native MTP | 7/8 · 16m 54s | 6/8 · 21m 51s | 19m 52s / 9.6s | 532,687 |
| Muse Spark Open 816B | 6/8 · 28m 14s | 7/8 · 39m 15s | 21m 27s / 21.0s | 582,983 |

## Four practical answers

- **Which model is the fastest starting point for these jobs?** DeepSeek with Pi had the shortest median and solved 8/8 at each starting size. Median session time increased by 30% for DeepSeek, 29% for GLM, and 39% for Muse between the two panels. Both panels used one seed.
- **How much does faster generation help?** At a 512K start, native MTP lifted warm decode from 45.2 to 98.9 tokens/s for DeepSeek and 23.0 to 47.1 for GLM. For the tasks solved under both settings, summed session time fell 7.7% across four DeepSeek pairs and 2.4% across three GLM pairs. The first cold wait and the median of five cached follow-ups in the table are times to the first streamed token in the controlled ladder.
- **How many agents can work together?** In the separate staggered DeepSeek test, two agents solved both jobs in 5m 9s versus 5m 31s sequentially. Groups of three and four reached three and four simultaneous requests and solved 2/3 and 3/4 jobs. Both matched sequential groups solved every job. These were the original task contexts. The four-agent peak of 554,283 prompt tokens was summed across requests.
- **How far does the prompt grow?** Every 512K run began with 524,288 tokens in native usage and zero from cache. Tool calls, outputs and conversation turns pushed the observed peaks in the table higher. Pi logged zero automatic compactions across 64 coding runs, including the MTP-off controls. One Muse solve took 82m. The largest addition was 58,695 tokens. Leave space above the initial prompt for the files, tool output, and conversation a coding agent accumulates.

## What a compaction pause can cost

In a manual GLM + Pi test, Pi estimated 301,640 tokens when compaction was triggered. The summary request took 606s. The next request contained 39,067 tokens with zero cache hits and took another 81s to reach the first token. The task passed all its checks. Pi recorded zero automatic compactions across the 64 longer coding runs. [GLM compaction turn timings](evidence/t6-m2-compaction-uncapped-turns.csv)

## Why the harness timings differ

The table above holds Pi fixed and compares models with two exact starting sizes. The separate Pi, OpenCode, and DeepSeek Harness comparison holds the DeepSeek model fixed and reuses the original tasks, with starting prompts of roughly 100K–165K. Pi took a median of 2.8m in that harness comparison, versus 6.6 and 8.5m at the two longer starts. Compare harness timings within the original workload.

## Power and thermal readings

Across the eight primary 512K sessions per model, the median of the session-average package power samples was 136 W for DeepSeek, 113 W for GLM and 156 W for Muse. Package power sums CPU, GPU and ANE readings. All 9,002 macOS memory-pressure samples in those 24 sessions were normal, with zero observed swap growth per session. In the separate thermal series, macOS reported Heavy for 1,923 of 4,332 Muse samples (44%). The thermal label is a sampled OS state. The published task CSV includes the raw summary counts for each session.

## Reproduce the comparison

Use the frozen job fixture and grading tests. Match the pinned model quantizations, engine builds and Pi settings from the logs. Start each controlled ladder with an empty prefix cache and check the native prompt-token count. Append five incremental turns to the same conversation and report their median first-token wait. For the full coding comparison, report clean solves and wall time for all attempts. The benchmark-only oMLX listener used the aggressive guard, Muse used a 192 GiB SSD prefix cache, and the wired memory cap was 498,073 MiB. The two-hour runaway cap and excluded infrastructure attempts are documented in the summary.

This panel measures single-machine local performance on the frozen workloads. A frontier cloud model or a smaller Mac would need a matched run for a direct comparison.

[Run summary](evidence/long-context-summary.json) · [Task results](evidence/long-context-tasks.csv) · [Turn timings](evidence/long-context-turns.csv) · [Concurrency results](evidence/overnight-20261129.json)
