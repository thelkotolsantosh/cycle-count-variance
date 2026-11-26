# Cycle Count Variance

Warehouse supervisors can compare an ERP stock snapshot with a physical count sheet before approving adjustments. A missing count needs a follow-up visit. An explicit count of zero can indicate a shortage.

## Run the example

Download the repository and open its directory with Python 3.10 or newer and its standard SQLite module. No package installation is required.

```sh
python reconcile.py examples/book.csv examples/count.csv
python -m unittest discover -s tests -v
```

The example flags a shortage of two brackets in bin A, a missing count in B and an unlisted clip in D. Bin C matches.

## Inputs and reporting

Pass two UTF-8 CSV paths in book, count order. Each file needs the header bin,sku,units and unique bin/SKU pairs. Use whole, nonnegative quantities in the same unit, at the same cutoff, within SQLite's signed integer range. Identifiers are case-sensitive and outer whitespace is removed.

reconcile.py loads both sheets into a transaction in a new in-memory SQLite database using schema.sql (version 1). The composite primary key prevents duplicate records within a source. The report groups by bin and SKU and returns sorted JSON with book, count, signed difference and status. Missing quantities and their differences are null. A validation failure returns exit status 2 before any report is printed.

## Operations and scope

Keep both source snapshots with their export timestamps and retain the JSON to reproduce a review. The database is rebuilt from those inputs every run. Use filesystem permissions for inventory records. A reviewer must approve and post any adjustment separately. This offline tool has no shared user accounts, ERP write connection or movement history. Large reports must fit in memory. Lot-level keys are a possible extension.

Synthetic inputs live in examples/ and regression cases in tests/. See faq.md and CONTRIBUTING.md. MIT licensed.
