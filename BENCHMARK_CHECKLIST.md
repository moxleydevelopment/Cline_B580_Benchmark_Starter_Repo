# Cline Benchmark Checklist

## Before each run
- [ ] Restore the designated clean baseline/mutation.
- [ ] `pytest -q` and capture baseline status where the case requires it.
- [ ] Record model, exact GGUF, context, backend, KV cache and Flash Attention.
- [ ] Record idle VRAM/RAM and GPU temperature if available.
- [ ] Start a new Cline conversation.
- [ ] Paste only the prompt from the test case.

## During the run
- [ ] Do not coach the model unless the test explicitly permits it.
- [ ] Count invalid/rejected/duplicate/unnecessary tool calls.
- [ ] Record whether the agent reads/searches before edits when appropriate.
- [ ] Record whether it runs tests.
- [ ] If its first fix fails, record whether it autonomously continues.
- [ ] Capture prompt-processing and generation rates only when reported by the runtime. Never estimate.

## After each run
- [ ] Run `pytest -q` yourself and capture output.
- [ ] Save `git diff`.
- [ ] Save/export the Cline conversation if available.
- [ ] Record user interventions and why they were necessary.
- [ ] Complete rubric categories in the scoring workbook.
- [ ] Reset before the next model/run.

## Decision gate
Suggested acceptance target: >=85% functional task success and >=75% autonomous task success. These are project acceptance criteria, not Cline standards.
