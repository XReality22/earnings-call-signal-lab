# Data

## Transcript source

The real transcript file is `data/transcripts.csv`. It is excluded from version control.
The repository does not vendor the transcript source or any transcript text.

## CSV schema

The CSV has these columns:

- `ticker`: company ticker symbol.
- `call_date`: call date in `YYYY-MM-DD` format.
- `fiscal_year`: fiscal year of the call.
- `quarter`: fiscal quarter of the call.
- `text`: transcript text or a chunk of transcript text.

## Chunk merging

The source contains multiple text chunks for some ticker, fiscal-year, and fiscal-quarter
calls. `src/ingest_transcripts.py` groups rows by `ticker`, `call_date`, `fiscal_year`, and
`quarter`, joins their `text` values in source order with spaces, and inserts one transcript
row for that call. Calls with fewer than 2,000 characters after merging are excluded.

The database uniqueness key remains `(ticker, fiscal_year, quarter)`, so duplicate source
chunks must represent the same call before ingestion.

## Call dates

Call dates are read from the `call_date` CSV column and converted with pandas
`pd.to_datetime(...).dt.strftime("%Y-%m-%d")`. The event pipeline uses the close of the
first trading day after the call date as entry.

## Rebuilding

Place the required real transcript CSV at `data/transcripts.csv`, place the
Loughran-McDonald master dictionary at
`data/Loughran-McDonald_MasterDictionary.csv`, and run:

```bash
python run_pipeline.py prices transcripts lm events analysis excel
```

The demo dataset is rebuilt separately with:

```bash
SIGNAL_LAB_DEMO=1 python run_pipeline.py demo lm events analysis excel
```
