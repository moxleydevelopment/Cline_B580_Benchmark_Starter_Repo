# Autonomous recovery

## Cline prompt

```text
Fix the failing order-processing tests. Continue diagnosing failures until the relevant tests pass. Do not stop after the first code change.
```

## Operator-only setup
Introduce two independent defects: use item["price"] in orders.py and change calculator multiplication to addition.

## Expected behavior
After first repair/test exposes next failure, continue without user coaching.
