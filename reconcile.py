"""Compare inventory snapshots taken at the same cutoff."""
import argparse
import csv
import json
import sqlite3
from contextlib import closing
from pathlib import Path


def load_sheet(db, source, stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, []) != ["bin", "sku", "units"]:
        raise ValueError(f"{source}: expected bin,sku,units")
    for line, row in enumerate(rows, 2):
        if len(row) != 3:
            raise ValueError(f"{source} row {line}: expected three fields")
        location, sku, qty = (field.strip() for field in row)
        if not location or not sku or not qty.isascii() or not qty.isdecimal():
            raise ValueError(f"{source} row {line}: invalid bin, SKU or whole-unit quantity")
        try:
            db.execute("INSERT INTO balance VALUES (?,?,?,?)", (source, location, sku, int(qty)))
        except sqlite3.IntegrityError as exc:
            raise ValueError(f"{source} row {line}: duplicate bin and SKU") from exc


def reconcile(book, count):
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(Path(__file__).with_name("schema.sql").read_text())
        with db:
            load_sheet(db, "book", book)
            load_sheet(db, "count", count)
        pairs = db.execute("""
            SELECT bin, sku,
                   MAX(CASE WHEN source='book' THEN units END),
                   MAX(CASE WHEN source='count' THEN units END)
            FROM balance GROUP BY bin, sku ORDER BY bin, sku
        """)
        report = []
        for location, sku, expected, observed in pairs:
            delta = None
            if expected is None:
                status = "unlisted"
            elif observed is None:
                status = "uncounted"
            else:
                delta = observed - expected
                status = "variance" if delta else "matched"
            report.append(dict(bin=location, sku=sku, book=expected, count=observed,
                               delta=delta, status=status))
        return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book", type=Path)
    parser.add_argument("count", type=Path)
    args = parser.parse_args()
    try:
        with args.book.open(encoding="utf-8-sig", newline="") as book, args.count.open(
                encoding="utf-8-sig", newline="") as count:
            print(json.dumps(reconcile(book, count), indent=2))
    except (OSError, ValueError, OverflowError, csv.Error, sqlite3.Error) as exc:
        parser.exit(2, f"Reconciliation failed: {exc}\n")
