from datetime import datetime
from decimal import Decimal
from pathlib import Path

from momo_analyzer.parser import parse_csv

SAMPLE = Path(__file__).parent.parent / "data" / "sample_statement.csv"


def test_parses_all_valid_rows():
    # 6 valid rows (the exact duplicate is still kept; dedup comes later).
    # The blank line and the "not-a-date" row must be skipped.
    assert len(parse_csv(SAMPLE)) == 6


def test_first_row_is_parsed_correctly():
    first = parse_csv(SAMPLE)[0]
    assert first.timestamp == datetime(2026, 11, 1, 8, 15, 2)
    assert first.type == "CASH_IN"
    assert first.amount == Decimal("1000.00")   # "1,000.00" in the file
    assert first.balance == Decimal("1050.00")


def test_amounts_are_decimal_not_float():
    assert all(isinstance(t.amount, Decimal) for t in parse_csv(SAMPLE))


def test_malformed_rows_do_not_crash(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text(
        "Date,Type,Description,Amount,Balance\n"
        "2026-11-01 08:00:00,AIRTIME,Top-up,abc,100.00\n"
        "2026-11-01 09:00:00,AIRTIME,Top-up,10.00,90.00\n"
    )
    assert len(parse_csv(bad)) == 1
