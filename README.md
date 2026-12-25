# Thread locking lab

Coordinate concurrent transfers with ordered locks and check that account balances are conserved.

**Python 3.10+ · Standard library** · Project milestone October 2025

## Run locally

From the repository directory, run

~~~sh
python locking.py
python -m unittest -v
~~~

## What to check

Four workers perform 8,000 transfers. Both accounts finish at 10,000 cents. Taking locks in account order avoids circular waits even when workers transfer in opposite directions.

## Data flow

```mermaid
flowchart LR
  A["Transfer requests"] --> B["Ordered locks"] --> C["Updated balances"]
```

## Validation

The test completed 8,000 transfers with both accounts ending at 10,000 cents.

## Design decision

Opposite transfers can wait on each other. Both workers acquire locks in ascending account order.

## Next step

Measure contention as the account count grows.

---

Standalone reconstruction using sample inputs. [Engineering portfolio](https://ryannguyen14-04.github.io/)
