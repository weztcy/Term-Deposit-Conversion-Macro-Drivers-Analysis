# Portfolio Project Data — Term Deposit Conversion & Macro Drivers Analysis

- **Category:** `data-analysis` (`Data Analytics`)
- **Accent Color:** `emerald`
- **Target Assets Folder:** `public/images/projects/term_deposit_conversion_macro/`
- **Required Local Images:** `banner.webp`, `slide01.webp` .. `slide15.webp`

## TypeScript Data (`ProjectCaseStudy`)

```typescript
{
  "id": "term-deposit-conversion-macro-drivers-analysis",
  "code": "PRO-92 // DA-20",
  "title": "Term Deposit Conversion & Macro Drivers Analysis",
  "category": "data-analysis",
  "categoryLabel": "Data Analytics",
  "year": "2026",
  "status": "Completed",
  "accentColor": "emerald",
  "repoUrl": "https://github.com/weztcy/Term-Deposit-Conversion-Macro-Drivers-Analysis",
  "license": "MIT License",
  "banner": "/images/projects/term_deposit_conversion_macro/banner.webp",
  "summary": "Analysis of 41,188 bank telemarketing contacts linking Euribor 3M regimes, campaign waves, and customer segments to term deposit conversions.",
  "projectDescription": "Investigates 41,188 direct marketing telemarketing records to quantify how Euribor 3M macroeconomic regimes, sequential campaign waves, contact channels, prior outcomes, and customer demographics drive term deposit subscription rates across Python statistical modeling and a Power BI dashboard.",
  "architectureSummary": "Raw CSV Profiling -> Non-Destructive Python Cleaning & Feature Engineering -> Statistical & LogReg Modeling -> Power BI PBIP Dashboard",
  "techStack": [
    "Python",
    "Pandas",
    "NumPy",
    "SciPy",
    "Scikit-learn",
    "Power BI",
    "DAX",
    "Power Query",
    "Canva"
  ],
  "telemetryMatrix": {
    "projectType": "Hybrid Data Analytics & BI Dashboard",
    "targetPlatform": "Power BI Desktop & Python Pipeline",
    "primaryDomain": "Retail Banking & Direct Marketing",
    "architecturePipeline": "Python ETL & Stats to Power BI PBIP",
    "testingAndAudit": "Verified",
    "projectStatus": "Completed",
    "projectYear": "2026"
  },
  "dataAnalyticsProjectInfo": {
    "projectType": "Macro-Driver Statistical Study & Power BI Dashboard",
    "developmentStatus": "Completed",
    "analysisYear": "2026",
    "dataDomain": "Retail Banking & Telemarketing",
    "projectCategory": "Data Analytics"
  },
  "dataAnalyticsBusinessContext": "Retail banking telemarketing teams face high contact costs and customer fatigue across tens of thousands of outbound calls. With an overall 11.27% conversion rate across 41,188 records, leadership needed evidence-based segmentation and macro-regime alignment to replace brute-force dialing with precision targeting.",
  "dataAnalyticsAnalyticalObjectives": [
    {
      "title": "Sequential Wave & Macro Regime Tracking",
      "description": "Measure term deposit conversion dynamics across 26 sequential monthly blocks and 3 structural macroeconomic waves without fabricating missing calendar years.",
      "targetMetric": "Conversion Rate & Lift per Wave"
    },
    {
      "title": "Macroeconomic Driver Sensitivity",
      "description": "Quantify associations between Euribor 3M regimes, employment variation rates, labor-market size, and subscription likelihood while accounting for multicollinearity.",
      "targetMetric": "Cramer's V & Correlation Coefficient"
    },
    {
      "title": "Channel, Prior-Outcome & Frequency Optimization",
      "description": "Compare cellular versus telephone outreach, measure lift from prior campaign successes, and pinpoint the diminishing-returns threshold for repeat dialing.",
      "targetMetric": "Call-Band Conversion & Lift"
    },
    {
      "title": "Demographic & Credit Profile Segmentation",
      "description": "Evaluate conversion patterns across age brackets, occupations, education levels, and credit/loan holdings to guide high-yield prospect prioritization.",
      "targetMetric": "Segment Conversion & Volume Share"
    }
  ],
  "dataAnalyticsDatasetOverview": {
    "dataSource": "Bank Direct Marketing Campaigns CSV",
    "dataPeriod": "26 Sequential Monthly Blocks (Mar–Dec)",
    "recordsCount": "41,188 Records",
    "variablesCount": "20 Raw / 48 Transformed Columns",
    "description": "Contact-level retail banking telemarketing dataset capturing customer demographics, loan and default attributes, current outreach mechanics, prior campaign recency/outcomes, and five European macroeconomic indicators alongside binary term deposit subscription outcomes."
  },
  "dataAnalyticsDataPreparation": [
    {
      "step": "01",
      "title": "Surrogate Key & Duplicate Profile Flagging",
      "description": "Inserted sequential record_id (1–41,188) and flagged 1,784 exact duplicate profiles across all 20 raw columns rather than deleting them, avoiding artificial inflation of the 11.27% baseline caused by missing customer IDs and call duration.",
      "badge": "Audit Integrity"
    },
    {
      "step": "02",
      "title": "Sentinel Separation & Semantic Unknown Preservation",
      "description": "Converted 39,673 sentinel pdays=999 entries into NULL pdays_clean paired with was_previously_contacted flags, normalized 'admin.' to 'admin', and preserved 12,718 'Unknown' cells as explicit analytical categories.",
      "badge": "Data Cleaning"
    },
    {
      "step": "03",
      "title": "Sequential Block & Macro-Wave Reconstruction",
      "description": "Derived 26 contiguous monthly blocks and 3 macro-aligned campaign waves deterministically from row transitions, alongside Euribor 3M regimes (< 1.5%, 1.5%–3.5%, > 3.5%), age brackets, and call-frequency bands.",
      "badge": "Feature Engineering"
    },
    {
      "step": "04",
      "title": "Power Query Typing & Deterministic Sort Keys",
      "description": "Configured Power Query M ingestion with explicit types and added sort-order columns (age_group_order, campaign_band_order, euribor_regime_order) to enforce chronological and ordinal axis sorting in Power BI.",
      "badge": "BI Modeling"
    }
  ],
  "analyticalMethodology": {
    "summary": "Combined Wilson 95% confidence intervals, Chi-Square and Cramer's V tests, Mann-Whitney U comparisons, and standardized L2 logistic regression (ROC-AUC 0.7933) with multicollinearity controls, duplicate sensitivity checks, and strict non-causal interpretation.",
    "methods": [
      {
        "name": "Wilson CI & Lift Benchmarking",
        "description": "Calculated 95% Wilson score confidence intervals and relative Lift ratios against the 11.27% baseline to evaluate segment performance without relying on external targets.",
        "badge": "Proportion Metrics"
      },
      {
        "name": "Chi-Square & Cramer's V Association Testing",
        "description": "Evaluated categorical independence across 14 dimensions, ranking campaign wave (V=0.3606), prior outcome (V=0.3205), and Euribor regime (V=0.2961) independent of sample size.",
        "badge": "Categorical Stats"
      },
      {
        "name": "Non-Parametric & Correlation Profiling",
        "description": "Applied two-sided Mann-Whitney U, point-biserial, and Spearman rank tests to handle heavily skewed call frequency and bimodal Euribor distributions.",
        "badge": "Non-Parametric"
      },
      {
        "name": "Standardized L2 Logistic Regression",
        "description": "Trained a multi-feature logistic model (in-sample ROC-AUC 0.7933) and audited coefficient sign reversals driven by macro multicollinearity (r=0.9722 between emp.var.rate and euribor3m).",
        "badge": "Multivariate"
      }
    ]
  },
  "analysisWorkflow": {
    "summary": "Ten-stage end-to-end analytical pipeline executing Python profiling, non-destructive cleaning, 48-column feature engineering, statistical testing, native Power BI dashboarding, and 15-slide executive storytelling.",
    "steps": [
      {
        "stepNumber": "01",
        "phase": "Business Understanding",
        "title": "Problem Framing & KPI Definition",
        "description": "Defined 5 business questions, baseline conversion KPIs, scope boundaries, and non-causal guardrails."
      },
      {
        "stepNumber": "02",
        "phase": "Data Profiling",
        "title": "Schema, Sentinel & Duplicate Audit",
        "description": "Profiled all 41,188 records across 20 columns, isolating pdays=999 sentinels, 12,718 'unknown' cells, and 1,784 duplicate profiles."
      },
      {
        "stepNumber": "03",
        "phase": "Data Preparation",
        "title": "Cleaning & 48-Feature Transformation",
        "description": "Built bank_marketing_cleaned.csv and bank_marketing_transformed.csv with sequential waves, macro regimes, and demographic bands."
      },
      {
        "stepNumber": "04",
        "phase": "Statistical Analysis",
        "title": "Hypothesis Tests & Multivariate Model",
        "description": "Executed Chi-Square, Mann-Whitney U, duplicate sensitivity checks, and L2 logistic regression (ROC-AUC 0.7933)."
      },
      {
        "stepNumber": "05",
        "phase": "BI Dashboarding",
        "title": "Single-Page Power BI PBIP Build",
        "description": "Developed a 1600x1060 dark-mode Power BI dashboard with 3 global slicers, 5 KPI cards, sequential combo chart, and segment table."
      },
      {
        "stepNumber": "06",
        "phase": "Executive Reporting",
        "title": "Insights, Roadmap & 15-Slide Deck",
        "description": "Synthesized prioritized P1–P3 recommendations, 0–90 day action plan, and 15 visual presentation slides."
      }
    ]
  },
  "dataAnalyticsPresentationSlides": [
    {
      "slideNumber": 1,
      "title": "Cover Slide: Term Deposit Conversion & Macro Drivers Analysis",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide01.webp"
    },
    {
      "slideNumber": 2,
      "title": "Executive Summary: Baseline & Context Priority",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide02.webp"
    },
    {
      "slideNumber": 3,
      "title": "Business Context & Problem Statement",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide03.webp"
    },
    {
      "slideNumber": 4,
      "title": "Business Objectives & Analytical Questions",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide04.webp"
    },
    {
      "slideNumber": 5,
      "title": "Dataset Overview & Scope Boundaries",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide05.webp"
    },
    {
      "slideNumber": 6,
      "title": "Data Quality & Preparation Pipeline",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide06.webp"
    },
    {
      "slideNumber": 7,
      "title": "Analytical Methodology & Approach",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide07.webp"
    },
    {
      "slideNumber": 8,
      "title": "Overall Performance Overview (11.27% Baseline)",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide08.webp"
    },
    {
      "slideNumber": 9,
      "title": "Key Findings I: Macro Drivers & Campaign Waves",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide09.webp"
    },
    {
      "slideNumber": 10,
      "title": "Key Findings II: Channel, History & Call Frequency",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide10.webp"
    },
    {
      "slideNumber": 11,
      "title": "Key Findings III: U-Shaped Age & Occupation Segmentation",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide11.webp"
    },
    {
      "slideNumber": 12,
      "title": "Business Insights & Governance Implications",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide12.webp"
    },
    {
      "slideNumber": 13,
      "title": "Business Recommendations & 0–90 Day Action Plan",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide13.webp"
    },
    {
      "slideNumber": 14,
      "title": "Conclusion & Controlled Testing Next Steps",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide14.webp"
    },
    {
      "slideNumber": 15,
      "title": "Appendix: Statistical Verification & Sensitivity Checks",
      "imageUrl": "/images/projects/term_deposit_conversion_macro/slide15.webp"
    }
  ],
  "dataAnalyticsKeyFindings": [
    {
      "metricValue": "24.02%",
      "metricLabel": "Low-Euribor CR",
      "title": "Low Interest-Rate Regime Drives 68.43% of Subscriptions",
      "description": "Contacts made when Euribor 3M is below 1.5% convert at 24.02% (2.13x lift, generating 3,175 of 4,640 subscriptions), compared to just 4.83% when Euribor exceeds 3.5%.",
      "impactTag": "Macro Drivers"
    },
    {
      "metricValue": "52.14%",
      "metricLabel": "Wave 3 Conversion",
      "title": "Selective Wave 3 Outreach Outperforms High-Volume Wave 1",
      "description": "Wave 3 absorbed only 5.00% of total dialing volume (2,058 calls) yet achieved a 52.14% conversion rate (4.63x lift), contrasting sharply with Wave 1's 4.84% across 27,690 calls.",
      "impactTag": "Campaign Waves"
    },
    {
      "metricValue": "65.11%",
      "metricLabel": "Prior Success CR",
      "title": "Previous Campaign Success Delivers 5.78x Conversion Lift",
      "description": "Prospects with poutcome='success' convert at 65.11% (Cramer's V=0.3205), rising to 67.00% when followed up within 6–10 days versus 8.83% for never-contacted leads.",
      "impactTag": "Lead Momentum"
    },
    {
      "metricValue": "14.74%",
      "metricLabel": "Cellular CR",
      "title": "Cellular Outreach Nearly Triples Fixed-Line Telephone",
      "description": "Cellular contacts convert at 14.74% (accounting for 83.04% of total subscriptions) compared to 5.23% on fixed-line telephone, maintaining superiority across every Euribor regime.",
      "impactTag": "Channel Mix"
    },
    {
      "metricValue": "3.11%",
      "metricLabel": "Above 10 Calls CR",
      "title": "Repeat Dialing Suffers Severe Diminishing Returns",
      "description": "Calls 1–2 generate 75.67% of all subscriptions (13.04% on the first call), whereas pushing past 10 attempts drops conversion to 3.11% (0.28x lift) and drives contact fatigue.",
      "impactTag": "Call Cadence"
    },
    {
      "metricValue": "47.21%",
      "metricLabel": "Age 65+ CR",
      "title": "U-Shaped Demographic Response & Non-Significant Loan Burden",
      "description": "Seniors aged 65+ (47.21%) and youth < 25 (23.97%) far exceed ages 35–54 (8.65%), while Students (31.43%) and Retired (25.23%) lead efficiency and Admin delivers top volume (1,352 conversions); housing and loan flags are insignificant (p > 0.05).",
      "impactTag": "Segmentation"
    }
  ],
  "recommendationsAndConclusion": {
    "recommendations": [
      {
        "title": "Enforce a 3–5 Call Contact Cap & Cool-Off Rule",
        "action": "Cap outbound attempts at 3–5 calls per prospect to reclaim ~8.2% of dialing capacity lost to > 5 call attempts while retaining ~96% of historical conversions.",
        "priority": "HIGH"
      },
      {
        "title": "Prioritize 0–10 Day Follow-Ups for Prior Successes",
        "action": "Route prospects with poutcome='success' into automated 0–10 day CRM callback queues to capture 63.12%–67.00% historical conversion rates.",
        "priority": "HIGH"
      },
      {
        "title": "Standardize Cellular as Primary Outreach Channel",
        "action": "Shift primary telemarketing dialing to cellular channels (14.74% CR vs 5.23% telephone) across all macroeconomic regimes.",
        "priority": "HIGH"
      },
      {
        "title": "Align Campaign Volume & Pre-Screening to Euribor 3M Regimes",
        "action": "Expand selective outreach during low-Euribor windows (< 1.5%) and apply stricter pre-screening during high-rate cycles (> 3.5%), validated via A/B testing.",
        "priority": "MEDIUM"
      },
      {
        "title": "Deploy Age-Curve & Occupation Tailored Messaging",
        "action": "Match retirement-income positioning for 55+/65+ and Retired segments with flexible low-minimum deposits for < 25/Students and core Admin outreach.",
        "priority": "MEDIUM"
      },
      {
        "title": "Enrich CRM Schema with IDs, Timestamps & Deposit Values",
        "action": "Capture persistent customer_id, full calendar dates, call duration, and deposit amounts to enable longitudinal attribution, ROI modeling, and reduced Unknown credit gaps.",
        "priority": "STRATEGIC"
      }
    ],
    "conclusion": "Term deposit conversion grows through selective targeting rather than higher dial volume. Aligning outreach with low-Euribor windows, prioritizing prior successes within 10 days, favoring cellular channels, and capping calls at 3–5 attempts preserves ~96% of conversions while eliminating wasted capacity."
  },
  "dataAnalyticsSupportingFiles": [
    {
      "name": "01_bank_marketing_analysis.py",
      "format": "PY"
    },
    {
      "name": "analysis_metrics.json",
      "format": "JSON"
    },
    {
      "name": "dax_and_power_query_definitions.md",
      "format": "MD"
    },
    {
      "name": "TermDepositAnalysis.pbip",
      "format": "PBIP"
    },
    {
      "name": "Term Deposit Conversion & Macro Drivers Analysis.pptx",
      "format": "PPTX"
    },
    {
      "name": "bank_marketing_transformed.csv",
      "format": "CSV"
    }
  ]
}
```
