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

---

Standalone reconstruction using sample inputs. [More projects by Ryan Nguyen](https://github.com/ryannguyen14-04)
