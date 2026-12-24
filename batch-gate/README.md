# Spot a partial CSV import even when the job finishes successfully

A supplier sends four rows. Your worker finishes, the scheduler shows green, and only two products are visible. Which two went missing? A process exit code alone cannot tell the buyer whether the catalog is ready.

This exercise builds an import gate in Python. It keeps three questions separate. Did the program run? Did the file meet the import rules? Did the destination commit every expected row? We'll simulate the last step and return different exit codes for bad input and a short write.

## Run a four-row job

Use Python 3.9 or newer. Save the following as `gate.py` in an empty directory. All rows are fictional and processed in memory. The example needs no packages, network, accounts or real client files.

```python
import argparse
import csv
import io
import json
from collections import Counter
from decimal import Decimal, InvalidOperation
from typing import Dict, List

DATA = """sku,price
000817,19.20
A12,0.00
B20,
A12,5.00
"""


def validate(text: str) -> Dict[str, int]:
    reader = csv.DictReader(io.StringIO(text))
    if reader.fieldnames != ["sku", "price"]:
        raise ValueError("Unexpected header")
    rows: List[Dict[str, str]] = list(reader)
    if any(None in row or None in row.values() for row in rows):
        raise ValueError("Unexpected column count")

    keys = Counter(row["sku"].strip() for row in rows)
    counts = dict(total=len(rows), blank=0, duplicate=0, bad_price=0, ready=0)
    for row in rows:
        key = row["sku"].strip()
        if not key:
            counts["blank"] += 1
        elif keys[key] > 1:
            counts["duplicate"] += 1
        else:
            try:
                price = Decimal(row["price"].strip())
            except InvalidOperation:
                counts["bad_price"] += 1
                continue
            if not price.is_finite() or price < 0:
                counts["bad_price"] += 1
            else:
                counts["ready"] += 1
    return counts


def run() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--clean", action="store_true")
    parser.add_argument("--short-write", action="store_true")
    args = parser.parse_args()
    text = DATA
    if args.clean:
        text = text.replace("B20,", "B20,2.75").replace("A12,5", "C23,5")
    stats = validate(text)
    if stats["total"] == 0 or stats["ready"] != stats["total"]:
        print(json.dumps(dict(stats, committed=0, outcome="blocked")))
        return 2
    committed = stats["ready"] - int(args.short_write)
    complete = committed == stats["ready"]
    print(json.dumps(dict(stats, committed=committed,
                          outcome="complete" if complete else "short")))
    return 0 if complete else 3


if __name__ == "__main__":
    raise SystemExit(run())
```

The SKU stays a string so `000817` survives. Counting all keys first means both rows for A12 go to review. Keeping the first would silently choose a price. We check for a blank ID before checking duplicates, and only validate the price for a unique ID. Each rejected row gets exactly one primary reason. A price of zero is allowed in this example. A missing price is never converted to zero.

## Reproduce three outcomes

Run each command separately. Two intentionally exit with a nonzero status.

| Command | Ready | Committed | Outcome | Exit |
| --- | ---: | ---: | --- | ---: |
| `python3 gate.py` | 1 | 0 | blocked | 2 |
| `python3 gate.py --clean` | 4 | 4 | complete | 0 |
| `python3 gate.py --clean --short-write` | 4 | 3 | short | 3 |

For the first run, two duplicates plus one missing price explain all three rejected rows. Nothing is written when validation fails. In the third run, all rows pass but the simulated destination acknowledges only three. A validation-only dashboard would miss this incident.

## Use the signal in a scheduled worker

Replace the simulated count with a query against a staging table for this particular batch. Compare the expected and committed **sets of identifiers** before publishing. Equal counts alone could hide one duplicate and one missing item. Keep a stable batch identifier across retries and reconcile an interrupted attempt before replaying it. Never append a whole batch again just because a response timed out.

Emit a count of runs grouped by `outcome`, and a separate row count grouped by a small set of rejection reasons. Keep raw identifiers, filenames and customer prices out of metric labels. Treat an unexpected header or malformed row as a parser failure, distinct from the three demo outcomes. Add a separate alert for a missed schedule, since a process that never starts cannot emit an error.

This gate checks completeness only. Define allowed decimal precision, currency, product units and source-specific formatting with the importer before using real prices.

For the manual review step, try [the offline catalog checker](../catalog-check.html). For supplier PDFs, [Tablify](https://tablify.tech/?utm_source=github&utm_medium=guide&utm_campaign=batch_gate) can prepare an initial spreadsheet when you have permission to upload it. Validate the extracted rows before import.

[Ask about a paid batch review](mailto:tablify-pagesnapshot@agentmail.to?subject=Batch%20import%20review). Include approximate volume and the failure mode. Leave out files, credentials, names and real product identifiers.
