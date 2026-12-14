# Data Management – Term Project
Data preparation based on the **Stack Overflow Annual Developer Survey 2025**.

## Progress: project requirements

| Requirement (project instructions) | Status | Where |
|---|---|---|
| Research questions | ✅ done | `reports/research_questions.md` |
| 1. Independent data acquisition | ✅ done | `01_first_look` (survey), `02_world_bank_data` (World Bank) |
| 2. Data quality assessment (source, usefulness, generalisability) | ✅ done | `03_quality_and_cleaning`, Part 1 |
| 3. Data cleaning and preprocessing (incl. integration) | ✅ done | `03_quality_and_cleaning`, Parts 2–3 |
| 4. Exploratory data analysis | ✅ done | `04_eda` |
| 5. Variable transformation (incl. new variables) | ✅ done | `07_transformation` |
| 6. Outlier analysis | ✅ done | `05_outliers` |
| 7. Missing data analysis (patterns, imputation) | ✅ done | `06_missing_data` |
| 8. Selection of variables and records | ✅ done | `08_selection` |
| Report | ⏳ to do | `reports/` |
| Presentation (max. 15 min) | ⏳ to do | `reports/` |

Every notebook starts with a table of the requirements it covers and a short summary of what was done.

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
  survey_outliers_treated.csv   survey_clean + outlier flags and treated pay (comp_usd)
  outlier_log.csv       outlier rules, counts and decisions
  survey_imputed.csv    + dropout / routing flags, logical and random-forest imputation (with *_imputed flags)
  imputation_log.csv    imputed variables, methods and counts
  survey_transformed.csv  + 47 new variables (log pay, PPP pay, pay/GDP, groups, codes, dummies, z-scores)
  data_dictionary.csv   description of every new variable
  scaling_parameters.csv  means and SDs used for the z-scores
  category_orders.json  order of the labelled categories (used by scripts/helpers.py)
  rq1_pay.csv           analysis file RQ1: 17,027 professional developers with valid pay
  rq2_premium.csv       analysis file RQ2: 16,436 respondents in 58 countries with >= 30 respondents
  rq3_ai.csv            analysis file RQ3: 33,651 respondents who answered the AI questions
  rq4_jobsat.csv        analysis file RQ4: 21,818 professional developers who answered JobSat
  record_selection.csv  every record filter per research question and the respondents left after it
  variable_selection.csv  role of every selected / dropped variable and the reason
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
| `scripts/05_outliers.ipynb` | outlier analysis: global vs country-relative methods for pay, unit-error check, experience by age, careless answers, sensitivity analysis |
| `scripts/06_missing_data.ipynb` | missing data: sources (dropout, routing, ...), patterns, MCAR/MAR tests, logical imputation, comparison of 4 imputation methods, final imputation |
| `scripts/07_transformation.ipynb` | transformations: log / Box-Cox, PPP, pay/GDP, experience squared and groups, ordinal codes, grouping, dummies, z-scores |
| `scripts/08_selection.ipynb` | selection of records (step-by-step flow) and variables (relevance, missing values, variation, redundancy) for each research question; one analysis file per question |
| `scripts/helpers.py` | `load_clean()`: loads a processed file with the category order restored; `show_rows()` and `before_after()` for the inspection cells |

### How to read the notebooks: Look → Change → Check
Every change to the data is preceded by the evidence that led to it and followed by a check:

- **🔍 Look**: the rows and counts that are affected (e.g. the respondents with a blank `WorkExp`, the question text from the codebook);
- **✏️ Change**: the change itself, with a short reason;
- **✅ Check**: the same rows before and after, and a count showing that nothing else changed.

The original columns are never overwritten when a decision could be debated (e.g. `ConvertedCompYearly` is kept next to the treated `comp_usd`).

## Requirements
Python 3, pandas, numpy, matplotlib, scipy, scikit-learn, jupyter (see `requirements.txt`).
