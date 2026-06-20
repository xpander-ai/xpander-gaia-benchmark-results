# Comparison Context

The GAIA leaderboard changes over time. For live rankings, see the official [GAIA leaderboard space](https://huggingface.co/spaces/gaia-benchmark/leaderboard).

This page lists stable reference points from the original GAIA paper ([Mialon et al., 2023](https://arxiv.org/abs/2311.12983)) and the xpander.ai result published in this repository.

## Baselines from the GAIA paper — validation set

| System | L1 | L2 | L3 | Avg |
|---|---:|---:|---:|---:|
| GPT-4 Turbo (zero-shot) | 9.4% | 1.3% | 0.0% | 3.6% |
| GPT-4 + plugins | 30.3% | 9.7% | 0.0% | 13.3% |
| AutoGPT-4 | 15.1% | 0.6% | 0.0% | 5.3% |
| **Human reference** | **93.9%** | **91.2%** | **65.4%** | **83.5%** |

Source: Table 2 in the GAIA paper.

## xpander.ai — this repository

| System | L1 | L2 | L3 | Avg |
|---|---:|---:|---:|---:|
| **xpander.ai agent** (pass@2 cascade) | **92.5%** | **95.3%** | **73.1%** | **90.9%** |

Notes:
- Aggregation is pass@2 with Anthropic Opus 4.7 primary and OpenAI GPT-5.5-pro fallback — see [methodology.md](methodology.md).
- Validation split only. No use of GAIA test split.
