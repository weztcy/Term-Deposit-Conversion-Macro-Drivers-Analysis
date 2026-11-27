# Power Query M & DAX Definitions (Reproducibility Reference)

Dokumen ini mendokumentasikan skrip Power Query (M), struktur tabel model semantik, serta seluruh ukuran DAX (*measures*) yang digunakan pada *dashboard* Power BI [`../dashboard/power_bi/TermDepositAnalysis.pbip`](../dashboard/power_bi/TermDepositAnalysis.pbip).

---

## 1. Power Query (M) — Ingestion & Data Typing

```powerquery
let
    Source = Csv.Document(
        File.Contents("c:\Users\Dimas\Documents\Business_Intelligence_Datasets\03. Power BI\18_Term Deposit Conversion & Macro Drivers Analysis\dataset\bank_marketing_transformed.csv"),
        [Delimiter=",", Columns=48, Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(
        PromotedHeaders,
        {
            {"record_id", Int64.Type}, {"age", Int64.Type}, {"job", type text},
            {"marital", type text}, {"education", type text}, {"default", type text},
            {"housing", type text}, {"loan", type text}, {"contact", type text},
            {"month", type text}, {"day_of_week", type text}, {"campaign", Int64.Type},
            {"pdays", Int64.Type}, {"previous", Int64.Type}, {"poutcome", type text},
            {"emp.var.rate", type number}, {"cons.price.idx", type number},
            {"cons.conf.idx", type number}, {"euribor3m", type number},
            {"nr.employed", type number}, {"y", type text}, {"job_clean", type text},
            {"pdays_clean", type number}, {"was_previously_contacted", type text},
            {"is_exact_duplicate_profile", type logical},
            {"duplicate_profile_count", Int64.Type}, {"unknown_field_count", Int64.Type},
            {"y_binary", Int64.Type}, {"target_status", type text},
            {"campaign_block_id", Int64.Type}, {"campaign_wave", type text},
            {"wave_order", Int64.Type}, {"month_order", Int64.Type},
            {"month_label", type text}, {"block_label", type text},
            {"day_order", Int64.Type}, {"day_label", type text},
            {"age_group", type text}, {"job_label", type text},
            {"education_label", type text}, {"marital_label", type text},
            {"contact_label", type text}, {"poutcome_label", type text},
            {"campaign_band", type text}, {"pdays_band", type text},
            {"euribor_regime", type text}, {"emp_var_regime", type text},
            {"loan_profile", type text}
        },
        "en-US"
    ),
    AddAgeOrder = Table.AddColumn(ChangedTypes, "age_group_order", each if [age_group] = "< 25" then 1 else if [age_group] = "25–34" then 2 else if [age_group] = "35–44" then 3 else if [age_group] = "45–54" then 4 else if [age_group] = "55–64" then 5 else if [age_group] = "65+" then 6 else 99, Int64.Type),
    AddCampOrder = Table.AddColumn(AddAgeOrder, "campaign_band_order", each if [campaign_band] = "1 Kali" then 1 else if [campaign_band] = "2 Kali" then 2 else if [campaign_band] = "3 Kali" then 3 else if [campaign_band] = "4–5 Kali" then 4 else if [campaign_band] = "6–10 Kali" then 5 else if [campaign_band] = "> 10 Kali" then 6 else 99, Int64.Type),
    AddEurOrder = Table.AddColumn(AddCampOrder, "euribor_regime_order", each if [euribor_regime] = "Rendah (< 1.5%)" then 1 else if [euribor_regime] = "Menengah (1.5%–3.5%)" then 2 else if [euribor_regime] = "Tinggi (> 3.5%)" then 3 else 99, Int64.Type)
in
    AddEurOrder
```

---

## 2. Sort-Order Columns (`BankMarketing`, Dihitung pada Power Query M)

Kolom urut berikut (`age_group_order`, `campaign_band_order`, `euribor_regime_order`) dihitung langsung pada tahap Power Query M di atas (ekuivalen dengan logika `SWITCH` berikut) agar proyek `.pbip` tetap portabel tanpa ketergantungan *cache* awal:

```dax
age_group_order =
SWITCH(
    BankMarketing[age_group],
    "< 25", 1,
    "25–34", 2,
    "35–44", 3,
    "45–54", 4,
    "55–64", 5,
    "65+", 6,
    99
)

campaign_band_order =
SWITCH(
    BankMarketing[campaign_band],
    "1 Kali", 1,
    "2 Kali", 2,
    "3 Kali", 3,
    "4–5 Kali", 4,
    "6–10 Kali", 5,
    "> 10 Kali", 6,
    99
)

euribor_regime_order =
SWITCH(
    BankMarketing[euribor_regime],
    "Rendah (< 1.5%)", 1,
    "Menengah (1.5%–3.5%)", 2,
    "Tinggi (> 3.5%)", 3,
    99
)
```

---

## 3. DAX Measures (`_Measures`)

```dax
Total Contacts = COUNTROWS(BankMarketing)

Total Conversions = SUM(BankMarketing[y_binary])

Conversion Rate = DIVIDE([Total Conversions], [Total Contacts], 0)

Baseline Conversion Rate = CALCULATE([Conversion Rate], ALL(BankMarketing))

Lift vs Baseline = DIVIDE([Conversion Rate], [Baseline Conversion Rate], 0)

Avg Campaign Calls = AVERAGE(BankMarketing[campaign])

Avg Euribor 3M = AVERAGE(BankMarketing[euribor3m])

Previously Contacted Pct =
DIVIDE(
    CALCULATE(COUNTROWS(BankMarketing), BankMarketing[was_previously_contacted] = "Yes"),
    [Total Contacts],
    0
)

Share of Conversions =
DIVIDE(
    [Total Conversions],
    CALCULATE([Total Conversions], ALL(BankMarketing)),
    0
)
```
