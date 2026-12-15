# Cline B580 Benchmark

Repeatable benchmark for comparing local GGUF models in Cline on a 12 GB Intel Arc B580.

## Objective
Measure correctness, autonomous recovery, Cline tool use, repository understanding, code quality, and performance. Do not rank models by tokens/sec alone.

## Quick start
1. Create a Python virtual environment.
2. `pip install -r requirements.txt`
3. Run baseline: `pytest -q`
4. Read `BENCHMARK_CHECKLIST.md`.
5. For each test case, restore a clean Git state, start a new Cline task, record the run in `artifacts/Cline_Benchmark_Scoring.xlsx`, then save the diff and transcript.

## Models
- Qwen3.5 9B Q6_K: primary daily-driver candidate.
- Gemma 4 12B IT QAT Q4_0: reasoning/tool-loop competitor.
- Optional Qwen3.5 Guard Q6_K: tool-call specialist experiment.

## Baseline app
`benchmark_app` is a deliberately small order-processing package with unit tests. The checked-in app starts healthy. Each test case tells the benchmark operator which mutation to introduce before giving Cline the prompt. Keep the mutation hidden from the model except through repository/tool inspection.
