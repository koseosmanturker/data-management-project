# Research questions

**Topic:** Pay, working conditions and AI adoption of software developers worldwide
**Data:** Stack Overflow Developer Survey 2025 (individual level, 49,191 respondents)
+ World Bank World Development Indicators (country level, 2020–2024)

The project only **prepares** the data that would be needed to answer these questions.
The questions themselves are not answered; no models are estimated.

---

## RQ1. What explains differences in developers' pay?
*How is yearly compensation related to experience, education, job role, company size,
remote work and the income level of the country?*

| | |
|---|---|
| **Target variable** | `ConvertedCompYearly` (USD per year); log-transformed for modelling |
| **Explanatory variables** | `WorkExp`, `YearsCode`, `EdLevel`, `DevType`, `OrgSize`, `RemoteWork`, `ICorPM`, `Industry`, `Age`; country: `gdp_pc_ppp`, `income_group`, `region` (World Bank) |
| **Records** | employed full-time or self-employed professional developers who report a salary |
| **Preparation needed** | outliers in pay (values from 1 USD to 50 million USD), implausible experience values (up to 100 years), 51% missing pay, grouping of rare `DevType` / `Industry` categories, ordinal coding of `EdLevel`, `OrgSize`, `Age` |
| **Social/economic relevance** | returns to experience and education in a global, highly mobile labour market |

## RQ2. Are developers better paid, relative to their country, in poorer or richer countries?
*How large is a developer's pay compared with average income in the country
(the "developer premium"), and how does it depend on the country's income level?*

| | |
|---|---|
| **Target variable** | new variable `comp_to_gdp_pc` = `ConvertedCompYearly` / GDP per capita (USD); alternative: pay in PPP terms |
| **Explanatory variables** | `income_group`, `gdp_pc_ppp`, `unemployment_pct` (World Bank); `WorkExp`, `RemoteWork`, `Employment` (survey) |
| **Records** | as RQ1, only countries with World Bank data; countries with very few respondents may be grouped or excluded |
| **Preparation needed** | integration of the two sources via country codes (`data/processed/country_mapping.csv`), choice of reference year, PPP conversion of salaries, check of the survey's own currency conversion against official exchange rates |
| **Social/economic relevance** | software work as a route to high income in developing countries; global inequality |

## RQ3. Who uses AI tools, and who sees AI as a threat to their job?
*How are the use of AI tools and the perception of AI as a job threat related to
experience, age, job role and the country's level of development?*

| | |
|---|---|
| **Target variables** | `AISelect` (use and frequency of use), `AISent` (attitude, ordinal), `AIThreat` (yes / no / not sure) |
| **Explanatory variables** | `WorkExp`, `Age`, `DevType`, `EdLevel`, `OrgSize`, `MainBranch`, `LanguageHaveWorkedWith` (multi-select → dummies); country: `income_group`, `internet_users_pct` |
| **Records** | all respondents who answered the AI section (about 68%) |
| **Preparation needed** | ordinal coding of answer scales, treatment of "Unsure" / "I'm not sure", missing-data pattern of the AI block (respondents who stopped before the end of the survey) |
| **Social/economic relevance** | effects of AI on skilled work and on the labour market |

## RQ4. What is related to developers' job satisfaction?
*How is job satisfaction related to remote work, pay, company size, role and the use of AI?*

| | |
|---|---|
| **Target variable** | `JobSat` (0–10 scale) |
| **Explanatory variables** | `RemoteWork`, `ConvertedCompYearly` (log), `OrgSize`, `ICorPM`, `Industry`, `WorkExp`, `AISelect`; `JobSatPoints_*` (what matters most to the respondent) |
| **Records** | employed respondents (46% of `JobSat` is missing, mostly because the question was asked only of people in a developer job) |
| **Preparation needed** | analysis of whether `JobSat` is missing because of the survey's routing or for other reasons, imputation where appropriate, recoding of `RemoteWork` (5 categories → remote / hybrid / in-person) |
| **Social/economic relevance** | quality of work, remote work after the pandemic |

---

## Generalisability (to be discussed in the data quality section)
The survey is a **self-selected online sample**, promoted mainly through Stack Overflow
and its social media channels. Respondents are therefore not a random sample of all
developers: frequent Stack Overflow users, English speakers and some countries
(e.g. USA, Germany) are likely over-represented. Results can be generalised at most to
"developers who use Stack Overflow", not to all developers or all IT workers.
The country-level comparison (RQ2) is limited for countries with few respondents.
