# Data Management – Term Project
Data preparation based on the **Stack Overflow Annual Developer Survey 2025**.

## Folder structure
```
data/raw/          original data, never modified
  results.zip      survey responses (zip of the original results.csv, 49,191 rows × 172 columns)
  schema.csv       codebook: variable names, question texts, question types
  survey.pdf       full questionnaire
  worldbank_indicators_<date>.csv   World Bank indicators, 2020-2024 (second source)
  worldbank_countries_<date>.csv    World Bank country list: region, income group
data/processed/    cleaned / transformed data
  country_mapping.csv   survey country name -> ISO3 code (to merge the two sources)
  survey_clean.csv      cleaned survey + World Bank country data (49,191 rows x 51 columns)
  cleaning_log.csv      every cleaning change and how many values it affected
  category_orders.json  order of the labelled categories (used by scripts/helpers.py)
scripts/           Jupyter notebooks (Python), run in numbered order
reports/research_questions.md   research questions
reports/figures/   plots saved by the notebooks
```

## Data sources
1. Stack Overflow Developer Survey 2025, public archive:
   `github.com/StackExchange/Survey`, folder `packages/archive/2025/`.
2. World Bank, World Development Indicators, through the API at `api.worldbank.org`
   (downloaded by `scripts/02_world_bank_data.ipynb`).

`results.csv` is 141 MB, above GitHub's 100 MB file limit, so it is stored as
`results.zip`. pandas reads it directly: `pd.read_csv("data/raw/results.zip", encoding="utf-8-sig")`.

## Notebooks
| Notebook | Content |
|---|---|
| `scripts/01_first_look.ipynb` | size, data types, missing values, compensation summary, multi-select columns |
| `scripts/02_world_bank_data.ipynb` | download World Bank indicators, check their missing values, match survey countries to ISO3 codes |
| `scripts/03_quality_and_cleaning.ipynb` | data quality assessment (source, usefulness, generalisability, currency conversion check), cleaning, merge with World Bank data |
| `scripts/04_eda.ipynb` | exploratory data analysis: distributions, relationships for each research question, correlations |
| `scripts/helpers.py` | `load_clean()`: loads `survey_clean.csv` with the category order restored |

## Requirements
Python 3, pandas, numpy, matplotlib, scipy, jupyter (see `requirements.txt`).
