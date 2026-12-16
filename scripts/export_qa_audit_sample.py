import random
import sqlite3
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from segment import split_sections

DB_PATH = ROOT / "data" / "signal_lab.db"
OUTPUT_PATH = ROOT / "docs" / "qa_audit_sample.csv"
SAMPLE_SIZE = 20
SEED = 20261215
EXCERPT_CHARS = 300


def main():
    con = sqlite3.connect(DB_PATH)
    rows = con.execute(
        "SELECT ticker, call_date, text FROM transcripts "
        "WHERE text IS NOT NULL AND length(text) > 2000"
    ).fetchall()

    with_split = []
    for ticker, call_date, text in rows:
        _, qa, found = split_sections(text)
        if not found:
            continue
        prep, qa, _ = split_sections(text)
        split_pos = text.find(qa)
        start = max(0, split_pos - EXCERPT_CHARS // 2)
        excerpt = text[start:start + EXCERPT_CHARS].replace("\n", " ")
        with_split.append((ticker, call_date, excerpt))

    rng = random.Random(SEED)
    sample = rng.sample(with_split, k=min(SAMPLE_SIZE, len(with_split)))
    pd.DataFrame(
        sample,
        columns=["ticker", "call_date", "excerpt_300_chars"],
    ).assign(
        date_correct="",
        split_correct="",
    ).to_csv(OUTPUT_PATH, index=False)
    print(f"Wrote {len(sample)} calls to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
