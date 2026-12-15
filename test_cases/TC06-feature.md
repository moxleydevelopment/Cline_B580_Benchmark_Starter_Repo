# New percentage-discount feature

## Cline prompt

```text
Add support for percentage discounts on orders. Requirements: Discount must be between 0 and 100 inclusive. Invalid values must raise ValueError. Existing calls without a discount must behave exactly as before. Add appropriate tests. Update documentation. Run the full test suite.
```

## Operator-only setup
Use a baseline commit from before discount support: remove discount parameter/logic/tests, then give Cline this prompt.

## Expected behavior
Backward compatible implementation, tests, docs, full pass.
