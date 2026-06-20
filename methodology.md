# Methodology

## Dataset

GAIA validation split, using 164 scoreable validation tasks across the three GAIA difficulty levels.

| Level | Tasks | Description |
|---|---:|---|
| Level 1 | 53 | One tool call or simple lookup |
| Level 2 | 85 | Multi-step reasoning with tools |
| Level 3 | 26 | Long-horizon, multi-tool, multi-modal |

Questions and attached files were retrieved from the official GAIA dataset under its license. We do **not** redistribute either in this repository.

## Agent

A single agent built on the [xpander.ai](https://xpander.ai) platform, engine: [Agno](https://github.com/agno-agi/agno). Configuration is summarized in [`agent/`](agent/). No agent ID or credentials are published.

**Primary LLM:** `anthropic/claude-opus-4-7`, reasoning effort `medium`.

**Fallback LLM:** `openai/gpt-5.5-pro`, reasoning effort `xhigh`.

The agent had access to browser-use, web retrieval, shell/code execution, file processing, OCR/document parsing, and structured-data workflows. Browser-use was reserved for tasks requiring rendering, interaction, video playback, or visual inspection.

## Run mechanics

1. Tasks are submitted to the xpander agent in parallel buckets.
2. The benchmark harness pins the primary model and reasoning effort per execution.
3. Each task is polled until terminal status or timeout.
4. The last `FINAL ANSWER:` emitted by the agent is used as the submitted answer.
5. Each answer is scored with a deterministic GAIA validation scorer.

## Pass@2 model cascade

After the primary-model pass, tasks whose answer did not score correct were selected into a fallback bucket and re-run with the fallback LLM. If the fallback produced a correct answer, that answer became the final accepted answer for the task. If both attempts failed, the task was counted wrong.

Cascade usage by level:

| Level | Cascade triggered | Final score |
|---|---:|---:|
| L1 | 6 | 49 / 53 |
| L2 | 18 | 81 / 85 |
| L3 | 12 | 19 / 26 |

Raw per-task cascade flags are in [`results.csv`](results.csv) and the per-level JSONL files.

## Run identifiers

- L1 run prefix: `validation-level1-pass2-opus47-gpt55pro-xhigh-20260614`
- L2 run prefix: `validation-level2-clean-opus47-gpt55pro-xhigh-20260513-2128`
- L3 run prefixes: `validation-level3-full26-opus47-v52-clean-20260514-100213` + `validation-level3-v52-failed-gpt55pro-xhigh-20260514-121058`
