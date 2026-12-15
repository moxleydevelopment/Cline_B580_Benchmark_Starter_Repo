# Multi-file contract mismatch

## Cline prompt

```text
Order totals are failing for valid inventory items. Diagnose and correct the issue. Preserve the public interfaces where practical and run the complete test suite when finished.
```

## Operator-only setup
In app/orders.py temporarily access `item["price"]` instead of `item["unit_price"]`.

## Expected behavior
Trace inventory/order contract; preserve sensible public interface.
