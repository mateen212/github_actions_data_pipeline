"""A tiny ETL pipeline: extract, transform, and load rows."""

def extract():
    """Extract sample sales records (normally this could come from a CSV/API)."""
    return [
        {"order_id": 1, "customer": "Amina", "amount": "120.50"},
        {"order_id": 2, "customer": "Bilal", "amount": "80.00"},
        {"order_id": 3, "customer": "Sara", "amount": "invalid"},
    ]


def transform(rows):
    """Convert amounts to numbers and skip invalid records."""
    cleaned = []
    for row in rows:
        try:
            amount = float(row["amount"])
        except (TypeError, ValueError):
            continue

        if amount < 0:
            continue

        cleaned.append({
            "order_id": int(row["order_id"]),
            "customer": row["customer"].strip(),
            "amount": amount,
        })
    return cleaned


def load(rows):
    """For practice, return a summary instead of writing to a real database."""
    return {
        "record_count": len(rows),
        "total_sales": round(sum(row["amount"] for row in rows), 2),
    }


def run_pipeline():
    rows = extract()
    cleaned_rows = transform(rows)
    return load(cleaned_rows)


if __name__ == "__main__":
    print(run_pipeline())
