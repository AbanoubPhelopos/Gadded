"""Read a 12-month electricity-consumption CSV with ``month`` and ``kwh`` columns."""
from __future__ import annotations

import csv
import io
import math

MAX_CSV_BYTES = 64 * 1024


def parse_consumption_csv(content: bytes) -> list[float]:
    """Return January–December kWh. Raises ``ValueError`` with a user-facing message."""
    if len(content) > MAX_CSV_BYTES:
        raise ValueError("The CSV file is larger than 64 KB.")
    try:
        reader = csv.DictReader(io.StringIO(content.decode("utf-8-sig")))
        reader.fieldnames = [(name or "").strip().lower() for name in reader.fieldnames or []]
        rows = list(reader)
    except (UnicodeDecodeError, csv.Error) as exc:
        raise ValueError("The file is not a readable UTF-8 CSV.") from exc
    if not {"month", "kwh"} <= set(reader.fieldnames):
        raise ValueError("The CSV needs two columns named month and kwh.")
    values: dict[int, float] = {}
    for row in rows:
        try:
            month, kwh = int(row["month"]), float(row["kwh"])
        except (TypeError, ValueError) as exc:
            raise ValueError("Each row needs a month number (1-12) and a kWh number.") from exc
        if month not in range(1, 13) or month in values:
            raise ValueError("Months must be 1 to 12, each listed once.")
        if not math.isfinite(kwh) or kwh <= 0:
            raise ValueError("Every kWh value must be greater than zero.")
        values[month] = kwh
    if len(values) != 12:
        raise ValueError("The CSV must contain all 12 months.")
    return [values[month] for month in range(1, 13)]
