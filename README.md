# Term Deposit Conversion & Macro Drivers Analysis

![Project Banner](screenshots/banner.webp)

![Project Type](https://img.shields.io/badge/Project_Type-Hybrid_Analytics-blue)
![Primary Language](https://img.shields.io/badge/Primary_Language-Python_%7C_DAX-blue)
![Analytics Tools](https://img.shields.io/badge/Analytics_Tools-Power_BI_%7C_Scikit--learn-orange)
![Data Processing](https://img.shields.io/badge/Data_Processing-Pandas_%7C_NumPy_%7C_Power_Query-informational)
![Visualization Tools](https://img.shields.io/badge/Visualization_Tools-Power_BI_Visuals_%7C_Canva-purple)
![Dashboard Platform](https://img.shields.io/badge/Dashboard_Platform-Power_BI-red)
![Dataset Format](https://img.shields.io/badge/Dataset_Format-CSV_%2F_PBIP-green)
![Project Status](https://img.shields.io/badge/Project_Status-Completed-success)
![Project Year](https://img.shields.io/badge/Project_Year-2026-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Project Overview

This hybrid data analytics project investigates **41,188** retail banking direct telemarketing records to quantify how macroeconomic regimes, sequential campaign waves, outreach channels, prior campaign outcomes, and customer demographics associate with term deposit subscriptions. Using Python for deterministic data profiling, cleaning, feature engineering, and statistical modeling alongside a single-page native Microsoft Power BI project (`PBIP`) and a 15-slide executive presentation, the analysis translates observational patterns into actionable telesales targeting, frequency-capping, and capacity-allocation rules.

## Business Understanding

Retail banking telemarketing operations incur substantial agent capacity costs and risk customer fatigue when outbound calling relies on high-volume dialing rather than contextual prioritization. Across **41,188** campaign interactions, overall term deposit conversion reaches **11.27%** (`4,640` subscriptions; 95% Wilson CI: `10.96%–11.57%`), leaving **88.73%** (`36,548` contacts) unconverted and revealing severe allocation inefficiencies across macroeconomic cycles and repeat-calling behavior.

- **Problem Statement:** Heavy outbound call volume (`67.23%` of all contacts, or `27,690` calls) occurred during high-interest-rate periods (`Euribor 3M > 3.5%` / Wave 1) where conversion averaged only **4.84%**, while excessive repeat dialing (`> 10` calls, up to `56` attempts) yielded just **3.11%** conversion.
- **Objective 1 — Macro & Wave Tracking:** Measure conversion dynamics across `26` sequential monthly blocks and `3` structural macroeconomic waves without fabricating missing calendar years.
- **Objective 2 — Macroeconomic Sensitivity:** Quantify how `euribor3m`, `emp.var.rate`, `nr.employed`, `cons.price.idx`, and `cons.conf.idx` associate with subscription probability while accounting for severe multicollinearity.
- **Objective 3 — Channel & Cadence Optimization:** Compare `cellular` versus `telephone` outreach performance, identify the diminishing-returns threshold for `campaign` call frequency, and measure lift from `poutcome` and `pdays`.
- **Objective 4 — Customer Segmentation & Executive Reporting:** Profile conversion disparities across `age`, `job`, `education`, `marital`, and credit/loan status, and consolidate all KPIs into an interactive dark-mode Power BI dashboard with strict non-causal guardrails.

## Dataset & Data Sources

The project starts from a single flat CSV dataset ([`bank-direct-marketing-campaigns.csv`](dataset/bank-direct-marketing-campaigns.csv)) capturing customer demographics, current campaign execution, prior campaign history, and European macroeconomic indicators, and produces two versioned analytical outputs inside [`dataset/`](dataset/) without altering the raw source file.

| Dataset | Source | Coverage / Grain | Rows | Columns | Format |
| :--- | :--- | :--- | ---: | ---: | :--- |
| [`bank-direct-marketing-campaigns.csv`](dataset/bank-direct-marketing-campaigns.csv) | Bank Direct Marketing Campaigns (raw source) | 1 row = 1 campaign contact across 10 months (`mar`–`dec`, 26 sequential blocks) and 5 weekdays | 41,188 | 20 | CSV |
| [`bank_marketing_cleaned.csv`](dataset/bank_marketing_cleaned.csv) | Output of Stage 4 cleaning in [`01_bank_marketing_analysis.py`](scripts/01_bank_marketing_analysis.py) | Preserves all raw rows with surrogate key `record_id`, cleaned `pdays_clean`, and duplicate/unknown audit flags | 41,188 | 27 | CSV |
| [`bank_marketing_transformed.csv`](dataset/bank_marketing_transformed.csv) | Output of Stage 5 transformation in [`01_bank_marketing_analysis.py`](scripts/01_bank_marketing_analysis.py) | Analytical fact table adding `y_binary`, `campaign_block_id`, `campaign_wave`, binned bands, macro regimes, and UI labels | 41,188 | 48 | CSV |

## Tech Stack

| Category | Technology | Purpose |
| :--- | :--- | :--- |
| Programming Language | Python | Automated data profiling, cleaning, feature engineering, statistical testing, and logistic regression |
| Data Processing | Pandas, NumPy | Vectorized tabular transformations, sequential block reconstruction, and group aggregations |
| Statistical Modeling | SciPy, Scikit-learn | Wilson 95% CI, Chi-Square, Cramér's V, Mann-Whitney U, Pearson/Spearman correlations, and standardized L2 logistic regression |
| Business Intelligence | Microsoft Power BI (`PBIP` / `TMDL` / `PBIR`) | Native single-page dark-mode interactive executive dashboard and semantic data model |
| Query & Measures | Power Query (M), DAX | Typed CSV ingestion, deterministic sort-order columns, and dynamic KPI/Lift measures |
| Presentation Design | Canva, PowerPoint (`.pptx`) | 15-slide executive storytelling deck and exported slide visuals |

## Analytical Workflow

All ten standard Data Analytics workflow stages were executed sequentially and verified against [`scripts/analysis_metrics.json`](scripts/analysis_metrics.json). Detailed stage reports are stored in [`reports/`](reports/).

| No. | Workflow | Status | Documentation |
| :---: | :--- | :--- | :--- |
| 1 | Business Understanding | Mandatory (Completed) | [01. Business Understanding.md](reports/01.%20Business%20Understanding.md) — Business problem, 5 analytical questions, baseline KPIs, scope, and non-causal assumptions. |
| 2 | Data Understanding & Inspection | Mandatory (Completed) | [02. Data Understanding.md](reports/02.%20Data%20Understanding.md) — 20-column schema inspection, granularity assessment, and 26-block chronological structure. |
| 3 | Data Profiling & Quality Assessment | Mandatory (Completed) | [03. Data Profiling & Quality Assessment.md](reports/03.%20Data%20Profiling%20%26%20Quality%20Assessment.md) — Descriptive statistics, `"unknown"` audit (`12,718` cells), `pdays = 999` sentinel, and `1,784` exact duplicate profiles. |
| 4 | Data Cleaning | Conditional (Completed) | [04. Data Cleaning.md](reports/04.%20Data%20Cleaning.md) — Non-destructive cleaning rules (`CLN-01` to `CLN-07`) producing `bank_marketing_cleaned.csv` (`41,188 × 27`). |
| 5 | Data Transformation & Preparation | Conditional (Completed) | [05. Data Transformation.md](reports/05.%20Data%20Transformation.md) — Engineering 21 analytical features (`campaign_wave`, `euribor_regime`, `age_group`, `campaign_band`, `loan_profile`) into `bank_marketing_transformed.csv` (`41,188 × 48`). |
| 6 | Exploratory Data Analysis (EDA) | Mandatory (Completed) | [06. Exploratory Data Analysis.md](reports/06.%20Exploratory%20Data%20Analysis.md) — Univariate distributions, bivariate splits, macro multicollinearity checks, and May aggregate distortion analysis. |
| 7 | Statistical Analysis | Conditional (Completed) | [07. Data Analysis.md](reports/07.%20Data%20Analysis.md) — Wilson CI, Chi-Square & Cramér's V, Mann-Whitney U, duplicate sensitivity test, and L2 logistic regression (`ROC-AUC = 0.7933`). |
| 8 | Data Visualization | Mandatory (Completed) | [08. Data Visualization.md](reports/08.%20Data%20Visualization.md) — Single-page Power BI layout (`1600 × 1060` px), dark executive theme, and schema/data QA validation. |
| 9 | Insight Generation & Interpretation | Mandatory (Completed) | [09. Business Insights & Recommendations.md](reports/09.%20Business%20Insights%20%26%20Recommendations.md) — Executive findings, root-cause guardrails, prioritized action plan (`P1`–`P3`), and monitoring indicators. |
| 10 | Reporting & Business Recommendation | Mandatory (Completed) | [10. Data Analysis Presentation.md](reports/10.%20Data%20Analysis%20Presentation.md) — 15-slide executive presentation structure, audience alignment, and cross-checked metrics. |

## Data Cleaning

Data cleaning was performed in [`scripts/01_bank_marketing_analysis.py`](scripts/01_bank_marketing_analysis.py) without modifying [`bank-direct-marketing-campaigns.csv`](dataset/bank-direct-marketing-campaigns.csv), preserving all **41,188** contact records while resolving sentinel distortion, missing primary keys, and text token inconsistencies.

| Rule ID | Target Column(s) | Cleaning Action | Rows / Cells Affected | Rationale |
| :--- | :--- | :--- | ---: | :--- |
| `CLN-01` | `record_id` | Inserted sequential surrogate primary key (`1` to `41,188`) | 41,188 rows | Enables row-level traceability and preserves chronological block order |
| `CLN-02` | Categorical columns | Applied `.str.strip()` and standardized `"unknown"` to `"Unknown"` | 12,718 cells | Preserves informative `"Unknown"` segment (`default = Unknown` converts at `5.15%`) |
| `CLN-03` | `job` → `job_clean` | Normalized trailing punctuation (`"admin."` → `"admin"`) | 10,422 rows | Removes punctuation inconsistency while keeping raw `job` intact |
| `CLN-04` | `pdays` → `pdays_clean` | Replaced sentinel `999` with `NaN` (`NULL`) | 39,673 rows | Prevents `999` from inflating mean days (`962.48` raw vs `6.01` actual days) |
| `CLN-05` | `pdays` → `was_previously_contacted` | Derived binary flag (`"No"` for `999`, `"Yes"` for `0–27`) | 41,188 rows | Separates new prospects (`96.32%`) from repeat contacts (`3.68%`) in BI slicers |
| `CLN-06` | All 20 raw columns | Flagged `is_exact_duplicate_profile` & `duplicate_profile_count` | 1,784 excess rows | Avoids upward bias (`11.27%` → `11.67%`) caused by missing `customer_id` and `duration` |
| `CLN-07` | 6 profile columns | Added `unknown_field_count` (`0–5` per contact) | 41,188 rows | Tracks semantic completeness per record for CRM auditing |

1. Retained all `8,597` `"unknown"` records in `default` (`20.87%`) and `990` simultaneous `"unknown"` records in `housing` and `loan` (`2.40%`) rather than dropping rows or imputing modes.
2. Preserved statistical outliers in `age` (`469` IQR outliers, max `98`), `campaign` (`2,406` IQR outliers, max `56`), and `cons.conf.idx` (`447` IQR outliers) as genuine domain phenomena handled via banding and non-parametric tests.
3. Reconciled post-cleaning totals against the raw dataset (`41,188` rows, `4,640` conversions, `1,515` valid `pdays_clean` records ranging `0–27`).

## Data Transformation & Preparation

Stage 5 engineered **21** derived analytical and UI-ready columns in [`bank_marketing_transformed.csv`](dataset/bank_marketing_transformed.csv) (`41,188 × 48`) so Power BI visuals maintain deterministic ordering and clean segmentation without inventing calendar years.

| Feature Group | Derived Columns | Transformation Logic | Analytical Purpose |
| :--- | :--- | :--- | :--- |
| Target Encoding | `y_binary`, `target_status` | Maps `y = "yes"` to `1` (`Berlangganan`), `"no"` to `0` (`Tidak Berlangganan`) | Enables additive DAX `SUM` conversions and rate calculations |
| Chronological Reconstruction | `campaign_block_id`, `block_label`, `campaign_wave`, `wave_order` | Cumulative month-transition ID (`1–26`) grouped into Wave 1 (`1–7`), Wave 2 (`8–17`), Wave 3 (`18–26`) | Tracks macro regime shifts sequentially without fabricating missing `year` values |
| Demographic & Credit Bands | `age_group`, `loan_profile` | Age brackets (`< 25` to `65+`) and 5-state KPR/personal loan combinations | Captures non-linear U-shaped age response and credit burden profiles |
| Campaign & Recency Bands | `campaign_band`, `pdays_band` | Call frequency tiers (`1` to `> 10` calls) and prior-contact recency (`0–5`, `6–10`, `> 10` days, `999`) | Quantifies call-fatigue diminishing returns and follow-up SLA windows |
| Macroeconomic Regimes | `euribor_regime`, `emp_var_regime` | Euribor thresholds (`< 1.5%`, `1.5%–3.5%`, `> 3.5%`) and employment variation regimes (`<= -1.5`, `-1.4–0.5`, `> 0.5`) | Isolates structural interest-rate and labor-market environments |
| Sort & Display Labels | `month_order`, `day_order`, `job_label`, `education_label`, `marital_label`, `contact_label`, `poutcome_label` | Numeric sort keys (`3–12`, `1–5`) paired with consistent Indonesian BI display labels | Prevents alphabetical axis sorting in Power BI visuals |

1. Reconstructed `26` sequential monthly blocks deterministically via `(month != month.shift()).cumsum()` aligned to macroeconomic shifts (`nr.employed` dropping from `>= 5,176.3` in Wave 1 to `4,963.6` by Block 26).
2. Added three numeric sort-order columns (`age_group_order`, `campaign_band_order`, `euribor_regime_order`) directly inside Power Query (M) so the `.pbip` model remains portable without pre-cached calculated columns.
3. Verified 100% row partition reconciliation across waves (`27,690 + 11,440 + 2,058 = 41,188`) and Euribor regimes (`13,216 + 287 + 27,685 = 41,188`).

## Statistical Analysis

Hypothesis testing and multivariate modeling in [`scripts/01_bank_marketing_analysis.py`](scripts/01_bank_marketing_analysis.py) quantified association strength, checked robustness against exact duplicate profiles (`11.27%` full vs `11.67%` deduplicated), and isolated multicollinearity across macroeconomic indicators.

| Variable / Test | Statistical Metric | Observed Result | p-value | Analytical Interpretation |
| :--- | :--- | ---: | ---: | :--- |
| `campaign_wave` (Chi-Square) | $\chi^2$ / Cramér's $V$ | `5,355.87` / `V = 0.3606` | `< 1e-300` | Strongest categorical association (`4.84%` Wave 1 vs `52.14%` Wave 3) |
| `poutcome` (Chi-Square) | $\chi^2$ / Cramér's $V$ | `4,230.52` / `V = 0.3205` | `< 1e-300` | Strong effect (`65.11%` prior success vs `8.83%` nonexistent) |
| `euribor_regime` (Chi-Square) | $\chi^2$ / Cramér's $V$ | `3,610.40` / `V = 0.2961` | `< 1e-300` | Strong interest-rate regime separation (`24.02%` low vs `4.83%` high) |
| `nr.employed` (Mann-Whitney / Pearson) | $r_{pb}$ / Spearman $\rho$ | `-0.3547` / `-0.2840` | `< 1e-300` | Strongest continuous negative correlation with conversion |
| `euribor3m` (Mann-Whitney / Pearson) | $r_{pb}$ / Spearman $\rho$ | `-0.3078` / `-0.2668` | `< 1e-300` | Subscribers contacted at median `1.266%` vs `4.857%` for non-subscribers |
| `housing` & `loan` (Chi-Square) | Cramér's $V$ | `0.0117` & `0.0052` | `0.0583` / `0.5787` | Not statistically significant at $\alpha = 0.05$ |
| Standardized L2 Logistic Regression | In-sample ROC-AUC | `0.7933` | — | Strong multi-feature ranking discrimination (`emp.var.rate` coef `-2.2572`, `contact_telephone` `-0.3504`) |

```python
# Standardized L2 Logistic Regression & Wilson 95% CI verification (scripts/01_bank_marketing_analysis.py)
X_scaled = StandardScaler().fit_transform(pd.concat([df[model_features], pd.get_dummies(df[cat_model_cols], drop_first=True, dtype=float)], axis=1))
clf = LogisticRegression(max_iter=1000, C=1.0, solver="lbfgs").fit(X_scaled, df["y_binary"])
auc = roc_auc_score(df["y_binary"], clf.predict_proba(X_scaled)[:, 1])  # Observed: 0.7933
```

## Data Dictionary

The table below documents the core raw attributes and engineered analytical fields used in [`bank_marketing_transformed.csv`](dataset/bank_marketing_transformed.csv) and the Power BI semantic model.

| Field Name | Type | Origin | Description / Domain Values |
| :--- | :--- | :--- | :--- |
| `record_id` | Integer | Engineered | Sequential surrogate key (`1` to `41,188`) preserving source order |
| `age` / `age_group` | Integer / Text | Raw / Engineered | Customer age (`17–98`) grouped into `< 25`, `25–34`, `35–44`, `45–54`, `55–64`, `65+` |
| `job_clean` / `job_label` | Text | Cleaned / Engineered | Occupation across `12` categories (`admin`, `blue-collar`, `technician`, `retired`, `student`, etc.) |
| `default`, `housing`, `loan` | Text | Raw | Credit default, mortgage, and personal loan status (`yes`, `no`, `Unknown`) |
| `contact` / `contact_label` | Text | Raw / Engineered | Outreach channel (`cellular` vs `telephone`) |
| `campaign` / `campaign_band` | Integer / Text | Raw / Engineered | Contacts during current campaign (`1–56`) banded into `1` to `> 10` calls |
| `pdays_clean` / `pdays_band` | Float / Text | Cleaned / Engineered | Actual days since prior contact (`0–27`; sentinel `999` mapped to `NULL` / `Belum Pernah (999)`) |
| `poutcome` / `poutcome_label` | Text | Raw / Engineered | Previous campaign outcome (`success`, `failure`, `nonexistent`) |
| `euribor3m` / `euribor_regime` | Decimal / Text | Raw / Engineered | Daily 3-month Euribor rate (`0.634%–5.045%`) grouped into Low (`< 1.5%`), Medium (`1.5%–3.5%`), High (`> 3.5%`) |
| `emp.var.rate`, `nr.employed`, `cons.price.idx`, `cons.conf.idx` | Decimal | Raw | Quarterly/monthly macroeconomic employment, CPI, and consumer confidence indicators |
| `campaign_block_id`, `campaign_wave` | Integer / Text | Engineered | Sequential monthly block (`1–26`) and 3 macro-aligned campaign waves |
| `y` / `y_binary` | Text / Integer | Raw / Engineered | Term deposit subscription outcome (`yes`/`no` mapped to `1`/`0`) |

## Dashboard

The single-page executive Power BI dashboard consolidates macro-regime trends, campaign execution efficiency, customer segmentation, and decision guardrails into a unified dark-mode canvas (`1600 × 1060` px) designed for Retail Banking leadership and Direct Marketing Operations teams.

![Power BI Executive Dashboard](dashboard/exports/dashboard_power_bi_16x9.png)

The dashboard follows a structured four-row visual hierarchy: Row 1 pairs the report context header with three global dropdown slicers; Row 2 displays five high-contrast KPI cards summarizing volume, conversions, conversion rate, call frequency, and average Euribor 3M; Row 3 contrasts the 26-block sequential volume-versus-conversion combo chart against prior-outcome and call-frequency efficiency charts; and Row 4 combines the U-shaped age curve, a 12-segment occupation table ranked by conversion rate and lift, and an executive insights and data-limitations panel.

**Key Performance Indicators (KPIs):**
- **Total Contacts (`[Total Contacts]`):** Aggregate campaign contact volume (`COUNTROWS(BankMarketing)`), establishing the baseline of `41,188` records.
- **Total Conversions (`[Total Conversions]`):** Total term deposit subscriptions (`SUM(BankMarketing[y_binary])`), totaling `4,640` successful conversions.
- **Conversion Rate (`[Conversion Rate]`):** Core effectiveness ratio (`DIVIDE([Total Conversions], [Total Contacts], 0)`), tracking performance against the `11.27%` overall baseline.
- **Avg. Campaign Calls (`[Avg Campaign Calls]`):** Mean outbound attempts per prospect (`AVERAGE(BankMarketing[campaign])`), benchmarking contact load at `2.57` calls.
- **Avg. Euribor 3M (`[Avg Euribor 3M]`):** Mean 3-month Euribor interest rate during outreach (`3.62%` baseline), anchoring conversion changes to macro regimes.
- **Lift vs Baseline (`[Lift vs Baseline]`):** Segment conversion rate divided by `[Baseline Conversion Rate]` (`1.00x` overall), highlighting high-yield pockets such as `5.78x` on prior successes.

**Interactive Features & Slicers:**
- **Global Dropdown Slicers:** Three top-right selectors allow instant filtering by **Campaign Wave** (`Gelombang 1–3`), **Euribor 3M Regime** (`Rendah`, `Menengah`, `Tinggi`), and **Contact Channel** (`Seluler` vs `Telepon Tetap`).
- **Cross-Visual Filtering:** Clicking any sequential block, prior outcome bar, call-frequency column, age bracket, or occupation row dynamically cross-filters all KPIs and companion visuals.
- **Deterministic Sort-by-Column:** Sequential blocks (`campaign_block_id`), age groups (`age_group_order`), call bands (`campaign_band_order`), and Euribor regimes (`euribor_regime_order`) sort chronologically or ordinally rather than alphabetically.

**Deliverable & Access Links:**
- **Power BI Project Source:** [TermDepositAnalysis.pbip](dashboard/power_bi/TermDepositAnalysis.pbip)
- **Semantic Model & Measures:** [_Measures.tmdl](dashboard/power_bi/TermDepositAnalysis.SemanticModel/definition/tables/_Measures.tmdl) and [dax_and_power_query_definitions.md](scripts/dax_and_power_query_definitions.md)

## Data Visualizations

Analytical storytelling from the executive presentation deck is documented across `15` sequential visualization slides (`Slide 01` through `Slide 15`) stored in [`screenshots/`](screenshots/), tracing the investigation from business framing and data governance to statistical findings and operational rollout.

### Slide 01 — Cover Slide: Term Deposit Conversion & Macro Drivers Analysis

![Slide 01 — Cover Slide](screenshots/Slide%2001.webp)

The opening cover slide establishes the project title, the `2026` analysis period, and executive authorship in a dark navy layout accented with emerald framing. It sets a formal executive tone for presenting evidence-based telemarketing and macroeconomic findings without relying on unverified calendar-year assumptions.

### Slide 02 — Executive Summary

![Slide 02 — Executive Summary](screenshots/Slide%2002.webp)

Three summary cards distill the core quantitative baseline: `41,188` direct marketing interactions, an `11.27%` conversion rate (`4,640` positive outcomes; 95% CI: `10.96%–11.57%`), and the central thesis to prioritize context over raw dialing volume. The slide frames the primary business decision around reallocating capacity away from low-yield repeat contacts toward higher-response customer segments.

### Slide 03 — Business Context & Problem Statement

![Slide 03 — Business Context & Problem Statement](screenshots/Slide%2003.webp)

A three-stage causal flow diagram connects massive outbound dialing volume, fluctuating macroeconomic interest conditions, and repetitive contact attempts to rising operational costs and customer fatigue. This visualization clarifies that the bank's challenge is not insufficient calling activity, but rather mistargeted outreach that buries top conversion opportunities beneath operational noise.

### Slide 04 — Business Objectives & Analytical Questions

![Slide 04 — Business Objectives & Analytical Questions](screenshots/Slide%2004.webp)

Five structured question cards map out the analytical agenda: establishing the conversion baseline, identifying when macro shifts alter customer response, comparing channel and prior-history effectiveness, determining a rational contact cap, and prioritizing customer segments. Together, these objectives convert raw telemarketing logs into concrete campaign allocation rules.

### Slide 05 — Dataset Overview & Scope

![Slide 05 — Dataset Overview & Scope](screenshots/Slide%2005.webp)

This overview summarizes the raw data footprint—`41,188` contact records and `20` original attributes organized across customer profile, contact context, campaign history, and macroeconomic indicators—while explicitly flagging the absence of `year` and call `duration` fields. Highlighting those boundaries upfront prevents data leakage and prevents misleading calendar extrapolations.

### Slide 06 — Data Quality & Preparation

![Slide 06 — Data Quality & Preparation](screenshots/Slide%2006.webp)

A five-step horizontal pipeline illustrates schema and data-type auditing, category standardization, explicit flagging of `"unknown"` values and exact duplicate profiles, feature engineering, and reconciliation validation. This visual emphasizes non-destructive auditability so original categories remain traceable and duplicate sensitivity can be tested independently.

### Slide 07 — Analytical Methodology & Approach

![Slide 07 — Analytical Methodology & Approach](screenshots/Slide%2007.webp)

The methodology roadmap tracks progression across five analytical layers: descriptive profiling, Chi-Square independence testing, multivariate L2 logistic modeling, cross-checking/sensitivity validation, and Lift plus ROC-AUC interpretation. It reinforces that the analytical goal is not just predictive accuracy, but a stable, explainable, and operationally actionable prospect ranking.

### Slide 08 — Overall Performance Overview

![Slide 08 — Overall Performance Overview](screenshots/Slide%2008.webp)

A donut chart visualizes the overall class distribution—`11.3%` (`11.27%`) conversions versus `88.7%` (`88.73%`) non-conversions—paired with KPI cards emphasizing that targeting improvements must be evaluated using Lift over the `11.27%` baseline. Framing performance around Lift prevents teams from mistaking sheer call volume for genuine campaign efficiency.

### Slide 09 — Key Findings I: Macro Drivers & Waves

![Slide 09 — Key Findings I — Macro Drivers & Waves](screenshots/Slide%2009.webp)

An illustrative dual-series line chart tracks the co-movement of macroeconomic conditions and response indices across waves alongside readout and guardrail cards. The metrics highlight that low-Euribor periods (`< 1.5%`) convert at `24.02%` (generating `68.4%` of all conversions) versus `4.83%` above `3.5%`, and Wave 3 reaches `52.14%`, while warning that observational associations require controlled experiments before causal policy claims.

### Slide 10 — Key Findings II: Channel, History & Frequency

![Slide 10 — Key Findings II — Channel, History & Frequency](screenshots/Slide%2010.webp)

Grouped bars compare response index decay across call frequencies (`1` to `5+` calls) for prospects with and without prior campaign success, paired with priority and contact-cap cards. The evidence demonstrates that prior successes achieve `65.11%` conversion (`5.78x` lift), cellular (`14.74%`) nearly triples fixed-line telephone (`5.23%`), and `1–2` calls capture `75.7%` of all conversions whereas `> 10` calls drop to `3.11%`.

### Slide 11 — Key Findings III: Customer Segmentation

![Slide 11 — Key Findings III — Customer Segmentation](screenshots/Slide%2011.webp)

A line chart maps the distinct U-shaped age conversion index curve from `< 25` through `65+`, complemented by segment callouts for occupation and credit profiles. Seniors aged `65+` convert at `47.21%` (`4.19x` lift) and youth `< 25` reach `23.97%` compared to `8.65%` among ages `35–54`, while Students (`31.43%`) and Retired customers (`25.23%`) lead efficiency and Admin (`1,352` subscriptions; `12.97%`) drives top volume.

### Slide 12 — Business Insights & Implications

![Slide 12 — Business Insights & Implications](screenshots/Slide%2012.webp)

Four strategic cards translate empirical findings into operational governance changes across telesales capacity planning, monthly evaluation, multi-feature targeting, and monitoring. In particular, managers are guided to decouple team performance reviews from macroeconomic swings and to track Lift, Conversion Rate, contact fatigue, and fairness simultaneously.

### Slide 13 — Business Recommendations & Action Plan

![Slide 13 — Business Recommendations & Action Plan](screenshots/Slide%2013.webp)

A three-horizon roadmap structures implementation across `0–30` days (contact cap, cool-off rules, and wave-aware conversion dashboards), `31–60` days (pilot prospect scoring combining history, channel, frequency, segment, and macro context), and `61–90` days (institutionalizing Lift, ROC-AUC, fatigue KPIs, and cross-functional reviews). Sequencing quick operational caps ahead of scoring pilots enables immediate waste reduction.

### Slide 14 — Conclusion & Next Steps

![Slide 14 — Conclusion & Next Steps](screenshots/Slide%2014.webp)

Built around the core takeaway *"Right customer. Right context. Right cadence."*, this slide pairs the strategic summary with four immediate execution steps. These next actions cover A/B testing contact caps and channel allocation, logging consistent CRM timestamps and outcomes, calibrating scoring models against Lift and ROC-AUC, and establishing a closed telesales-to-marketing feedback loop.

### Slide 15 — Appendix: Supporting Information

![Slide 15 — Appendix — Supporting Information](screenshots/Slide%2015.webp)

Six structured audit cards document statistical verification benchmarks: Cramér's V effect sizes (`wave: 0.3606`, `poutcome: 0.3205`, `euribor: 0.2961`, `age: 0.1715`), macro multicollinearity (`r = 0.9722` and `0.9452`), duplicate sensitivity (`41,188` at `11.27%` vs `39,404` deduplicated at `11.67%`), KPI formulas, and L2 logistic regression `ROC-AUC = 0.7933`. A closing footnote clarifies that presentation trend charts are illustrative while all decision numbers reflect validated dataset metrics.

## Key Findings & Insights

Analysis of **41,188** contacts (`4,640` conversions; `11.27%` baseline) shows that macro-wave context, prior campaign success, channel selection, and call-frequency discipline drive far larger conversion gaps than credit or loan ownership.

- **Macroeconomic Regime Dominance:** Low-Euribor outreach (`< 1.5%`, `32.09%` of contacts) accounts for **68.43%** of all term deposit subscriptions (`3,175 / 4,640`), whereas Wave 1 (`67.23%` of contacts) yields just **4.84%**.
- **Monthly Aggregate Distortion:** Pooling identical calendar month names hides regime transitions—for example, `May` converts at `3.09%` in Wave 1 (`Euribor = 4.858%`), `9.04%` in Wave 2 (`1.294%`), and `57.55%` in Wave 3 (`0.686%`).
- **Warm-Lead Momentum:** Prospects with `poutcome = success` convert at **65.11%** (`5.78x` lift), peaking at **67.00%** when re-contacted within a `6–10` day recency window.
- **Consistent Cellular Advantage:** `Cellular` (`14.74%`, delivering `83.04%` of total conversions) outperforms fixed-line `telephone` (`5.23%`) across both high (`5.72%` vs `3.92%`) and low (`24.63%` vs `18.47%`) Euribor regimes.
- **Sharp Diminishing Returns After 2–3 Calls:** Calls `1–2` (`68.50%` of contacts) generate **75.67%** of all conversions (`13.04%` on call 1), while `>= 6` calls (`3,385` contacts) contribute only **4.01%** (`3.11%` above `10` calls).
- **U-Shaped Demographics & Insignificant Loan Factors:** Seniors `65+` (`47.21%`) and youth `< 25` (`23.97%`) outpace mid-career ages `35–54` (`8.65%`), `Admin` contributes the highest volume (`1,352` subscriptions), and `housing` (`p = 0.0583`) and `loan` (`p = 0.5787`) show no statistically significant association.

| Finding | Evidence / Metric | Interpretation |
| :--- | :--- | :--- |
| Macro & Wave Separation | `Euribor < 1.5%`: `24.02%` (`2.13x` lift) vs `> 3.5%`: `4.83%`; Wave 3: `52.14%` (`V = 0.3606`) | High conversion in Wave 3 reflects both lower interest rates and tighter prospect selectivity, not rate cuts alone |
| Prior Success Lift | `poutcome = success`: `65.11%` (`5.78x` lift); `6–10` days recency: `67.00%` | Recent positive responders remain highly receptive to structured follow-up offers |
| Channel Gap | `Cellular`: `14.74%` (`3,853` conv.) vs `Telephone`: `5.23%` (`787` conv.) | Mobile outreach improves connection quality and conversion across all macro regimes |
| Call Frequency Saturation | `1` call: `13.04%` (`49.57%` share) vs `> 10` calls: `3.11%` (`0.28x` lift) | Dialing past 3–5 attempts destroys agent efficiency and heightens contact fatigue |
| Age & Occupation Segments | `65+`: `47.21%`, `Student`: `31.43%`, `Retired`: `25.23%`, `Admin`: `1,352` conv. | Product messaging and capacity allocation should balance niche high-yield tiers with core `Admin` volume |

## Reporting & Business Recommendations

Overall, improving term deposit acquisition efficiency requires shifting telemarketing governance from volume quotas to context-aware prioritization and strict contact-fatigue guardrails, while treating observational macro effects as decision context to be validated through controlled A/B testing.

1. **Enforce a 3–5 Call Contact Cap & Cool-Off Policy (Priority: High | 0–30 Days):** Stop outbound attempts after `3–5` unanswered or unconverted calls in a campaign; historically, `1–3` calls captured `88.04%` of conversions, while eliminating `> 5` call attempts (`3,385` contacts) reclaims ~`8.2%` of outbound capacity while preserving ~`96%` of historical subscriptions.
2. **Automate 0–10 Day Follow-Up Queues for `poutcome = success` (Priority: High | 0–30 Days):** Route prior subscribers into priority CRM callbacks within `0–10` days (`63.12%–67.00%` historical conversion) to capitalize on verified `5.78x` conversion lift.
3. **Default Outbound Dialing to Cellular Channels (Priority: High | 0–30 Days):** Prioritize `cellular` numbers (`14.74%` conversion, `83.04%` conversion share) over fixed-line `telephone` (`5.23%`) across all Euribor regimes.
4. **Calibrate Campaign Volume & Pre-Screening to `Euribor 3M` Regimes (Priority: Medium | 1–3 Months):** Scale selective outbound campaigns during low-rate windows (`< 1.5%`) and tighten pre-screening during high-rate periods (`> 3.5%`) while validating capacity shifts via A/B pilots.
5. **Deploy Segment-Tailored Value Propositions (`65+`, `Students`, `Retired`, `Admin`) (Priority: Medium | 1–3 Months):** Pair retirement-income security messaging for `55+ / 65+` and `Retired` prospects with low-minimum flexible deposits for `< 25 / Student` segments and core `Admin` outreach.
6. **Upgrade CRM Schema Governance (Priority: Strategic | 3–6 Months):** Add persistent `customer_id`, full calendar timestamps, call `duration`, and deposit monetary values to enable longitudinal ROI tracking and reduce `default = Unknown` (`20.87%`) blind spots.

## Analysis Presentation

An executive 15-slide presentation deck summarizes the business problem, data quality safeguards, statistical methodology, macro and behavioral findings, and a 90-day implementation roadmap for retail banking leadership.

- **Presentation Scope:** Covers Executive Summary, Problem Statement, Dataset Scope, Data Preparation, Statistical Methodology, Macro/Channel/Segment Findings, Business Implications, 0–90 Day Action Plan, Next Steps, and Statistical Appendix.
- **PowerPoint Deck (`.pptx`):** [Term Deposit Conversion & Macro Drivers Analysis.pptx](presentation/Term%20Deposit%20Conversion%20%26%20Macro%20Drivers%20Analysis.pptx)
- **PDF Deliverable Status:** A standalone `.pdf` export is not currently present in [`presentation/`](presentation/); export the `.pptx` file directly from PowerPoint or Canva if a PDF copy is required.

## Reproducibility & Execution

Both the Python analytical pipeline and the native Power BI project can be reproduced locally from the files included in this repository.

1. **Clone the Repository:**
   ```powershell
   git clone https://github.com/weztcy/Term-Deposit-Conversion-Macro-Drivers-Analysis.git
   cd "Term-Deposit-Conversion-Macro-Drivers-Analysis"
   ```
2. **Create a Python Environment & Install Dependencies:**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install pandas numpy scipy scikit-learn
   ```
3. **Run the Profiling, Cleaning, Transformation & Statistical Script:**
   ```powershell
   python scripts/01_bank_marketing_analysis.py
   ```
   This regenerates [`dataset/bank_marketing_cleaned.csv`](dataset/bank_marketing_cleaned.csv), [`dataset/bank_marketing_transformed.csv`](dataset/bank_marketing_transformed.csv), and [`scripts/analysis_metrics.json`](scripts/analysis_metrics.json).
4. **Open & Refresh the Native Power BI Project:**
   - Open [`dashboard/power_bi/TermDepositAnalysis.pbip`](dashboard/power_bi/TermDepositAnalysis.pbip) in **Microsoft Power BI Desktop**.
   - If your local repository path differs from the original data-source path in Power Query M, update the `File.Contents(...)` path in **Transform Data > Data Source Settings** to point to your local `dataset/bank_marketing_transformed.csv`, then click **Refresh**.

## Contributing

Contributions that improve analytical clarity, Power BI accessibility, or reproducibility documentation are welcome through the standard pull-request workflow:

1. Fork the repository.
2. Create a branch for the change.
3. Make the changes.
4. Validate or test the changes when applicable.
5. Commit and push the branch.
6. Open a pull request with a clear explanation.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

## Author & Contact

**Yohanes Dimas Pratama**

- GitHub: [github.com/weztcy](https://github.com/weztcy)
- Portfolio: [yohanesdimas.com](https://yohanesdimas.com)
- LinkedIn: [linkedin.com/in/yohanes-dimas](https://www.linkedin.com/in/yohanes-dimas)
