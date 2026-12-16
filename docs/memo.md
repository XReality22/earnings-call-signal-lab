# Earnings Call Signal Lab: Research Memo

## Question

Do words used in earnings calls predict stock performance after the call? The
preregistered study tested Loughran-McDonald language features for 5-, 10-, and
30-trading-day abnormal returns while controlling for the immediate post-call
reaction.

## Data

The real-data run reconstructed 156 earnings calls across 29 tickers. It produced
154 valid event studies, with 141 calls having a detected prepared-remarks/Q&A
split. The call-date range was 2019-05-23 to 2023-02-02.

The source CSV contains ticker, call date, fiscal year, quarter, and text chunks.
Chunks with the same ticker, call date, fiscal year, and quarter were merged into
one transcript. The source and dictionary files are excluded from version control.

## Method

Entry is the close of the first trading day after the call date. For each event,
abnormal return equals stock return minus pre-call beta times SPY return. Beta uses
only the pre-call window. Ticker-clustered OLS includes the immediate reaction as a
control. Features are cross-sectional z-scores within calendar quarter. The earliest
60% of events is training data and the latest 40% is untouched test data.

For the full LM feature-horizon table, sample sizes vary by feature. Level features
generally have 154 events and 61 test events; quarter-over-quarter change features
have 85 events and 35 test events; Q&A change features have 73 events and 26 test
events. Q&A-level features have 141 events and 52 test events.

## Results

No LM feature-horizon test survived the preregistered rule of adjusted p-value below
0.10 and the same-sign train/test IC requirement.

The strongest raw result was `lm_tone_qa` at 30 trading days: IC -0.2324716731,
clustered coefficient -0.0206155495, raw p-value 0.0045195350, and adjusted p-value
0.1627032599. This is a null finding with a negative raw association and failed FDR,
not a reliable signal or a causal result.

The prespecified conclusions were:

1. H1 was not supported. `lm_unc_qa_d` had positive coefficient/IC at 5 days and
   negative coefficient/IC at 30 days; no FDR-surviving result.
2. H2 was not supported. At 10 days, `lm_tone_full_d` had IC -0.0287866796 and
   coefficient 0.0006299245; `lm_tone_full` had IC -0.1151285147 and coefficient
   -0.0101867775. Neither survived FDR.
3. H3 was not supported. At 10 days, `lm_tone_qa_d` had IC -0.0470203477 and
   coefficient 0.0035625956; `lm_tone_prep_d` had IC -0.0371506742 and coefficient
   -0.0022352207. Neither survived FDR.
4. H4 was not evaluated because `ANTHROPIC_API_KEY` was not configured. No API call
   was made and no H4 result was invented.

With about 154 events, a rank correlation has a standard error near 0.08. A simple
95% threshold suggests only correlations above roughly 0.16 are significant, so the
analysis is underpowered for small effects.

## Limitations

The panel is small and uneven, uses 29 current software and IT-services index
members, and has survivorship and sector-concentration risk. Transcript timing is
ambiguous, quarter boundaries may be incomplete, and section detection is heuristic:
15 calls lacked a detected Q&A split. The source ends in 2023, and multiple feature
horizon tests require multiple-testing correction.

The transcript call-date and Q&A-split quality remains to be audited. The 20-call
audit sample is exported to `docs/qa_audit_sample.csv`; once filled in, its date and
split error rates can be reported in the README.

## Next Steps

1. Complete the hand audit of call dates and Q&A splits.
2. If an Anthropic API key is provided, test H4 on 10 calls, estimate cost, and only
   then run detected-Q&A calls; re-run features, analysis, and Excel export.
3. Review transcript chronology and source completeness, especially for change
   features and small-quarter coverage.
4. Consider larger external data, broader sectors, and longer out-of-sample periods
   before making a predictive claim.
