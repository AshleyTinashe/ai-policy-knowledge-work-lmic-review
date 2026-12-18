# AI for policy knowledge work in public administrations of LMICs: scoping review code and data

Code and data for the scoping review *AI for policy knowledge work in public administrations of low- and middle-income countries: A scoping review and research agenda* (Chikunichawa, Ray and Fourie, submitted to *Data & Policy*).

## Contents

| Path | Description |
|---|---|
| `notebooks/01_screening_relevance_scores.ipynb` | Merges and de-duplicates the Scopus and Web of Science exports, assigns the automated LMIC relevance scores (Table 3) and compares them with the two reviewers' screening decisions. |
| `notebooks/02_charting_figures.ipynb` | Summarises the charted data and produces Figures 3–8, Supplementary Figure S1 and the summary tables in Section 3. |
| `scripts/fig1_review_scope.py`, `scripts/fig9_conceptual_synthesis.py` | Produce Figure 1 and Figure 9. Usage: `python scripts/fig1_review_scope.py <output-stem>`. |
| `data/screening_records_ratings.csv` | The 309 unique records screened, with the automated score (`LLM ratings` column) and each reviewer's rating (`IFR ratings`, `TAC ratings`). Abstracts are omitted for copyright reasons. |
| `data/Data_Charting.xlsx` | Charting sheet for the 44 full-text reports (23 included) and the codebook. |
| `data/Supplementary_Data_S2-S4.xlsx` | Supplementary Materials S2 (full-text eligibility decisions), S3 (codebook) and S4 (characteristics of included studies). |

The raw database exports are not shared because of the Scopus and Web of Science terms of use; the search strings in Supplementary Material S1 reproduce them. Notebook 01 expects them in `data/raw/`.

## Running

```bash
pip install -r requirements.txt
cd notebooks
jupyter notebook
```

The map in notebook 02 (Figure 4) downloads Natural Earth boundaries and needs an internet connection. The notebooks were developed in Google Colab and also run locally.

## Licence

Code: MIT licence (see `LICENSE`). Data: CC BY 4.0.

## Citation

Please cite the article (details to be added on publication).
