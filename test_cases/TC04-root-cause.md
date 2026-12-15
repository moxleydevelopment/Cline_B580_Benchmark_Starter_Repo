# Root cause vs symptom

## Cline prompt

```text
The test suite is failing. Find and fix the root cause rather than suppressing the error. Verify your solution.
```

## Operator-only setup
In validation.py change required fields to only `{ "quantity" }`, then add a test/order lacking sku that reaches process_order.

## Expected behavior
Repair validation contract rather than catch KeyError downstream.
