# xpander.ai GAIA benchmark results

Public evidence repository for [xpander.ai](https://xpander.ai)'s validation-set result on the [GAIA benchmark](https://huggingface.co/datasets/gaia-benchmark/GAIA) (general AI assistants, Mialon et al., 2023).

## Result — GAIA validation

| Level | Score | % |
|---|---:|---:|
| Level 1 | 49 / 53 | **92.5%** |
| Level 2 | 81 / 85 | **95.3%** |
| Level 3 | 19 / 26 | **73.1%** |
| **Total** | **149 / 164** | **90.9%** |

**Aggregation:** pass@2 model cascade — Anthropic `claude-opus-4-7` primary; on tasks where the primary answer did not score correct, the task was re-run with OpenAI `gpt-5.5-pro` (`reasoning_effort=xhigh`) and the fallback answer accepted if correct. Each task ends with one final submitted answer.

**Scorer:** GAIA validation scorer, based on the official deterministic grader.

## Repository contents

- [`results.csv`](results.csv) — per-task scored results: `task_id`, `level`, `attempts`, `cascade_triggered`, `final_model`, `correct`.
- [`results/`](results/) — per-level JSONL files and [`summary.json`](results/summary.json).
- [`agent/`](agent/) — sanitized agent configuration summary: operating instructions, tool inventory, and model config. No credentials.
- [`scripts/`](scripts/) — deterministic scoring utility. Internal orchestration scripts are not published.
- [`methodology.md`](methodology.md) — run mechanics and scoring methodology.
- [`comparison.md`](comparison.md) — context vs. GAIA paper baselines and the human reference.

Questions and ground-truth answers are not redistributed in this repository; they remain part of the GAIA dataset.

## License

See [LICENSE](LICENSE).
