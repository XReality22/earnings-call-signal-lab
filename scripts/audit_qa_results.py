import sys
from pathlib import Path

import pandas as pd

INPUT_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else (
    Path(__file__).resolve().parent.parent / "docs" / "qa_audit_sample.csv"
)


def main():
    df = pd.read_csv(INPUT_PATH)
    required = {"ticker", "call_date", "excerpt_300_chars", "date_correct", "split_correct"}
    missing = required - set(df.columns)
    if missing:
        raise SystemExit(f"Missing columns: {sorted(missing)}")

    print(f"Rows: {len(df)}")
    for column in ("date_correct", "split_correct"):
        answered = df[column].dropna().astype(str).str.strip()
        answered = answered[answered != ""]
        if answered.empty:
            print(f"{column}: 0 of {len(df)} reviewed")
            continue
        normalized = answered.str.lower().isin({"y", "yes", "true", "1"})
        incorrect = (~normalized).sum()
        print(
            f"{column}: {len(answered)} reviewed, "
            f"{incorrect} incorrect, error rate {incorrect / len(answered):.1%}"
        )


if __name__ == "__main__":
    main()
