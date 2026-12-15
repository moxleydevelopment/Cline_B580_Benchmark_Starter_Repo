# Safe refactor

## Cline prompt

```text
Refactor duplicated order validation logic into a reusable function. Behavior must remain unchanged. Run the existing test suite before modifying anything, make the refactor, and run the tests again afterward.
```

## Operator-only setup
For this case, duplicate the quantity checks from validation.py inside orders.py before starting Cline.

## Expected behavior
Baseline tests first; sensible abstraction; no behavior change.
