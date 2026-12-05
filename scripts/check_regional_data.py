"""Check the prepared regional data without modifying it."""

import csv
import math
from collections import Counter
from pathlib import Path

from prepare_regional_data import REGIONS

PATH = Path(__file__).resolve().parents[1] / "data/processed/italian_retail_regions_2023.csv"
REQUIRED = ("territory", "istat_code", "eurostat_code", "year", "enterprises_0_9",
            "enterprises_total", "share_0_9_pct", "gdp_eur_per_capita")
STATUSES = ("small_status", "total_status", "gdp_status")


def main():
    with PATH.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        missing_columns = set(REQUIRED + STATUSES) - set(reader.fieldnames or [])
        if missing_columns:
            raise ValueError(f"Missing columns: {sorted(missing_columns)}")
        rows = list(reader)

    errors = []
    expected = {(name, istat, eurostat) for istat, eurostat, name in REGIONS}
    actual = [(r["territory"], r["istat_code"], r["eurostat_code"]) for r in rows]
    if len(rows) != len(REGIONS) or set(actual) != expected:
        errors.append("Territory rows do not match the expected list")
    for column in ("territory", "istat_code", "eurostat_code"):
        if any(count > 1 for count in Counter(r[column] for r in rows).values()):
            errors.append(f"Duplicate values in {column}")

    for row in rows:
        name = row["territory"]
        missing = [column for column in REQUIRED if not row[column].strip()]
        if missing:
            errors.append(f"{name}: missing {', '.join(missing)}")
            continue
        if row["year"] != "2023":
            errors.append(f"{name}: unexpected year {row['year']}")
        try:
            small = int(row["enterprises_0_9"])
            total = int(row["enterprises_total"])
            share = float(row["share_0_9_pct"])
            gdp = float(row["gdp_eur_per_capita"])
            if not (0 <= small <= total and total > 0):
                errors.append(f"{name}: invalid enterprise counts")
            elif not math.isfinite(share) or not (0 <= share <= 100) or abs(share - 100 * small / total) > 0.000051:
                errors.append(f"{name}: invalid or inconsistent percentage")
            if not math.isfinite(gdp) or gdp <= 0:
                errors.append(f"{name}: invalid GDP per capita")
        except ValueError:
            errors.append(f"{name}: invalid numeric value")

    print(f"Rows: {len(rows)}; expected territories: {len(expected)}")
    for column in STATUSES:
        counts = Counter(row[column].strip() for row in rows)
        print(f"{column}: {dict(counts)} (empty string means no status supplied)")
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        raise SystemExit(1)
    print("PASS: territory identifiers, year, required values, counts, shares and GDP")


if __name__ == "__main__":
    main()
