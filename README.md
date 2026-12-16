# Earnings Call Signal Lab

Do the *words* executives use on earnings calls predict how their stock performs afterward?
This repo ingests transcripts and prices, scores language with Loughran-McDonald data,
runs an event study with abnormal returns, and tests signals out-of-sample with a
multiple-testing correction. FinBERT and LLM scoring modules are included as optional
components; the real-data LM run is the only one completed.

## Quick start (verify everything works on synthetic data first)
```bash
pip install pandas numpy scipy openpyxl
SIGNAL_LAB_DEMO=1 python run_pipeline.py demo lm events analysis excel
python tests/test_events.py
```
Windows PowerShell: `$env:SIGNAL_LAB_DEMO=1; python run_pipeline.py demo lm events analysis excel`

## Real run
```bash
pip install -r requirements.txt
python run_pipeline.py prices transcripts lm events analysis excel
```
Needs: `data/transcripts.csv` and `data/Loughran-McDonald_MasterDictionary.csv` (see docs).

## Method (the parts that matter)
- **No look-ahead:** entry is the close of the first trading day *after* the call date.
- **Abnormal returns:** stock return minus beta x SPY, beta estimated only on pre-call data.
- **Controls:** the immediate price reaction is included so we test *drift*, not the reaction.
- **Inference:** ticker-clustered standard errors; Benjamini-Hochberg FDR across all tests.
- **Validation:** earliest 60% of events = train, latest 40% = test.

## Results
**Real-data run (Loughran-McDonald only):**
- 156 reconstructed earnings calls loaded; 154 valid event studies across 29 tickers.
- 141 calls had a detected prepared-remarks/Q&A split.
- Date coverage: 2019-05-23 to 2023-02-02.
- No LM feature-horizon test survived the preregistered decision rule (`p_fdr < 0.10`
  and same-sign train/test IC). The strongest raw result, `lm_tone_qa` at 30 trading
  days (IC = -0.2325, clustered coefficient = -0.0206, raw p = 0.0045,
  adjusted p = 0.1627), is described as no reliable signal: it failed FDR and had an
  unexpected negative sign rather than a causal finding.

With about 154 events, a Spearman rank correlation has a standard error near
`1/sqrt(n)`, approximately 0.08. Under a simple two-sided 95% threshold, only
correlations above roughly 0.16 could be significant. The panel is therefore underpowered
for reliable detection of small language-return relationships.

### Actual sample sizes

| Feature | Horizon | N | Test N |
|---|---:|---:|---:|
| `lm_tone_qa` | 30 | 141 | 52 |
| `lm_tone_full` | 30 | 154 | 61 |
| `lm_tone_qa` | 5 | 141 | 52 |
| `lm_tone_full` | 10 | 154 | 61 |
| `lm_tone_qa` | 10 | 141 | 52 |
| `lm_tone_full` | 5 | 154 | 61 |
| `lm_unc_prep_d` | 30 | 85 | 35 |
| `lm_unc_qa_d` | 5 | 73 | 26 |
| `lm_unc_qa` | 5 | 141 | 52 |
| `lm_tone_prep` | 30 | 154 | 61 |
| `lm_unc_full` | 10 | 154 | 61 |
| `lm_unc_qa` | 10 | 141 | 52 |
| `lm_unc_prep` | 10 | 154 | 61 |
| `lm_tone_qa_d` | 5 | 73 | 26 |
| `lm_unc_full_d` | 5 | 85 | 35 |
| `lm_tone_prep` | 10 | 154 | 61 |
| `lm_unc_qa_d` | 30 | 73 | 26 |
| `lm_unc_full_d` | 30 | 85 | 35 |
| `lm_tone_prep` | 5 | 154 | 61 |
| `lm_unc_full` | 5 | 154 | 61 |
| `lm_tone_qa_d` | 10 | 73 | 26 |
| `lm_tone_full_d` | 5 | 85 | 35 |
| `lm_unc_qa` | 30 | 141 | 52 |
| `lm_tone_prep_d` | 10 | 85 | 35 |
| `lm_unc_prep` | 30 | 154 | 61 |
| `lm_unc_prep_d` | 10 | 85 | 35 |
| `lm_unc_prep_d` | 5 | 85 | 35 |
| `lm_tone_prep_d` | 30 | 85 | 35 |
| `lm_unc_prep` | 5 | 154 | 61 |
| `lm_tone_prep_d` | 5 | 85 | 35 |
| `lm_tone_full_d` | 10 | 85 | 35 |
| `lm_unc_qa_d` | 10 | 73 | 26 |
| `lm_tone_qa_d` | 30 | 73 | 26 |
| `lm_tone_full_d` | 30 | 85 | 35 |
| `lm_unc_full` | 30 | 154 | 61 |
| `lm_unc_full_d` | 10 | 85 | 35 |

**Prespecified hypotheses**

| Hypothesis | Real-data result |
|---|---|
| H1: Q&A uncertainty change predicts lower subsequent returns | Not supported. `lm_unc_qa_d` had positive coefficient/IC at 5 days and negative coefficient/IC at 30 days; no feature-horizon result survived FDR. |
| H2: Overall tone change outperforms the overall tone level at 10 days | Not supported. At 10 days, the change IC was -0.0288 with coefficient +0.0006, versus -0.1151 and -0.0102 for the level; neither survived FDR. |
| H3: Q&A tone change outperforms prepared-remarks tone change at 10 days | Not supported. At 10 days, `lm_tone_qa_d` IC was -0.0470 versus -0.0372 for `lm_tone_prep_d`, but the coefficient signs differed and neither survived FDR. |
| H4: LLM-rated Q&A evasiveness predicts lower subsequent returns | **Pre-registered but not evaluated.** `ANTHROPIC_API_KEY` was not configured, so no API call or LLM scoring was performed and no H4 result is available. |

**Reproducibility and generated outputs**
- Public results table: [docs/results.csv](docs/results.csv)
- Data documentation: [docs/DATA.md](docs/DATA.md)
- Preregistered hypotheses: [docs/hypotheses.md](docs/hypotheses.md)
- Research memo: [docs/memo.md](docs/memo.md)
- The completed real-data pipeline scored only LM features. FinBERT and LLM scoring were
  not run and remain optional future steps.
- Synthetic demo results are not evidence for H1-H4.

## Limitations
In addition to the original limitations, the real run is based on a small, uneven panel
(154 valid events across 29 current index members) and is vulnerable to:
- Transcript CSV chunks being merged by ticker/fiscal-year/quarter key; this repair is now
  implemented in `src/ingest_transcripts.py`, but source chronology and exact document
  boundaries should be audited before external publication.
- Section detection being heuristic; 15 calls did not produce a detected Q&A in the LM run.
- The source ending in 2023 and price availability extending beyond it; findings may not
  generalize to later markets or macro regimes.
- Audit error rates for call dates and detected Q&A splits: pending hand review. Once
  `docs/qa_audit_sample.csv` is completed, report the date and split error rates from
  `python scripts/audit_qa_results.py`.
- Survivorship bias (current index members), transcript timing ambiguity, sector concentration,
  small sample, LLM training-data contamination, no transaction costs, and testing many
  features with multiple-testing correction.
