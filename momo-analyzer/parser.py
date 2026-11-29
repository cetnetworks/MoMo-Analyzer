from pathlib import Path

from momo_analyzer.models import Transaction


def parse_csv(path: str | Path) -> list[Transaction]:
    """Read a MoMo statement CSV and return a list of Transaction objects.

    Your job (Milestone 1):
      - Use the csv module (csv.DictReader is a good start).
      - Convert "Date" to a datetime  (format: 2026-11-01 08:15:02).
      - Convert "Amount" and "Balance" to Decimal. Watch out: some values
        contain thousands separators like "1,000.00".
      - Skip blank lines and malformed rows (bad date, bad amount, missing
        fields) instead of crashing. Think about what to do with them:
        silently skip? log a warning? count them? Decide and note it in
        your README's "design decisions".
      - Do NOT remove duplicates here. That belongs in the storage layer
        (Milestone 2), and you should be able to explain why.
    """
    raise NotImplementedError("Write me!")
