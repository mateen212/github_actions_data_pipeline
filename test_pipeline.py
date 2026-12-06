import pytest
from pipeline import extract, transform, load, run_pipeline


def test_extract_returns_records():
    rows = extract()
    assert len(rows) == 3
    assert rows[0]["order_id"] == 1


def test_transform_converts_amount_and_skips_invalid():
    rows = [
        {"order_id": 1, "customer": " Amina ", "amount": "12.5"},
        {"order_id": 2, "customer": "Bilal", "amount": "bad"},
    ]
    result = transform(rows)
    assert result == [
        {"order_id": 1, "customer": "Amina", "amount": 12.5}
    ]


def test_transform_skips_negative_amount():
    rows = [{"order_id": 1, "customer": "Amina", "amount": "-5"}]
    assert transform(rows) == []


def test_load_calculates_summary():
    rows = [
        {"order_id": 1, "customer": "Amina", "amount": 10.0},
        {"order_id": 2, "customer": "Bilal", "amount": 20.5},
    ]
    assert load(rows) == {"record_count": 2, "total_sales": 999.0}


def test_complete_pipeline():
    assert run_pipeline() == {"record_count": 2, "total_sales": 200.5}
