## 1. What does this project compare?

An ERP inventory snapshot and a physical count sheet taken at the same cutoff.

## 2. Which mistake does it help prevent?

A skipped count is easy to mistake for an empty bin. The report keeps them separate.

## 3. Who reviews the output?

A warehouse supervisor can use the discrepancies to request recounts.

## 4. Which statuses are possible?

Matched, variance, uncounted and unlisted describe each bin and SKU pair.

## 5. Which language runs it?

Python performs parsing, validation and JSON generation.

## 6. What stores the imported rows?

SQLite stores both sheets in one transaction in memory.

## 7. What runtime is needed?

Python 3.10 or later with sqlite3 available.

## 8. How do I install the utility?

Download the repository and keep schema.sql next to reconcile.py.

## 9. How is the cutoff configured?

Choose exports from the same point in time before running the command.

## 10. How do I run the sample?

Run python reconcile.py examples/book.csv examples/count.csv.

## 11. Where is the schema?

schema.sql creates version 1 of the balance table on each invocation.

## 12. How is a shortage calculated?

The signed delta equals counted units minus book units. A negative result is a shortage.

## 13. What headers must I use?

Use bin,sku,units in exactly that order in both files.

## 14. How do I save a report?

Redirect standard output to a JSON file and confirm a successful exit.

## 15. Can I use local bin codes?

Yes. Both sheets must use identical case and spelling for a location.

## 16. What happens on a duplicate?

The database rejects a repeated bin/SKU pair within the same sheet and processing stops.

## 17. Why is delta null?

One side of the comparison has no row for that pair.

## 18. How do I trace an unlisted item?

Look up its bin and SKU in the physical sheet and verify the book cutoff and item code.

## 19. How do I run regression checks?

Run python -m unittest discover -s tests -v from the repository root.

## 20. How should I propose a rule change?

Provide a small reproducible pair of sheets and the expected JSON fields.

## 21. Does it support fractional weights?

Use whole units only. Convert both exports to a common integer unit where appropriate.

## 22. Can it post adjustments?

Posting requires separate approval in the ERP. This tool produces a review report.

## 23. What extension could support batch tracking?

Add a lot identifier to both input contracts and the reconciliation key.

## 24. How should I protect the data?

Restrict filesystem access to the source exports and saved reports.

## 25. Where is recovery documented?

The README explains how to regenerate the report from retained snapshots.

