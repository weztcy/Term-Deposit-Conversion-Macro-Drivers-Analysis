"""End-to-end profiling, cleaning, transformation, EDA, and statistical analysis
for the Bank Direct Marketing Campaigns dataset.

Outputs:
- dataset/bank_marketing_cleaned.csv
- dataset/bank_marketing_transformed.csv
- scripts/analysis_metrics.json (verified metrics for reporting and Power BI DAX validation)
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = PROJECT_ROOT / "dataset" / "bank-direct-marketing-campaigns.csv"
CLEANED_PATH = PROJECT_ROOT / "dataset" / "bank_marketing_cleaned.csv"
TRANSFORMED_PATH = PROJECT_ROOT / "dataset" / "bank_marketing_transformed.csv"
METRICS_PATH = PROJECT_ROOT / "script" / "analysis_metrics.json"


def wilson_ci(successes: int, total: int, z: float = 1.959963984540054) -> tuple[float, float]:
    """Compute 95% Wilson score confidence interval for a binomial proportion."""
    if total == 0:
        return (0.0, 0.0)
    p = successes / total
    denom = 1.0 + z**2 / total
    center = (p + z**2 / (2.0 * total)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z**2 / (4.0 * total)) / total)) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def cramers_v(table: pd.DataFrame) -> tuple[float, float, float, int]:
    """Return (chi2, p_value, cramers_v, dof) for a contingency table."""
    chi2, p_val, dof, _ = stats.chi2_contingency(table)
    n = table.values.sum()
    min_dim = min(table.shape) - 1
    v = math.sqrt(chi2 / (n * min_dim)) if n > 0 and min_dim > 0 else 0.0
    return float(chi2), float(p_val), float(v), int(dof)


def segment_summary(df: pd.DataFrame, col: str, order: list[str] | None = None) -> list[dict]:
    """Compute volume, conversions, conversion rate, lift, and Wilson 95% CI by group."""
    overall_rate = df["y_binary"].mean()
    grouped = (
        df.groupby(col, observed=False)
        .agg(
            total_contacts=("y_binary", "count"),
            conversions=("y_binary", "sum"),
        )
        .reset_index()
    )
    grouped["share_contacts_pct"] = grouped["total_contacts"] / len(df) * 100.0
    grouped["share_conversions_pct"] = grouped["conversions"] / df["y_binary"].sum() * 100.0
    grouped["conversion_rate_pct"] = grouped["conversions"] / grouped["total_contacts"] * 100.0
    grouped["lift_vs_overall"] = (grouped["conversions"] / grouped["total_contacts"]) / overall_rate

    ci_lows, ci_highs = [], []
    for _, row in grouped.iterrows():
        lo, hi = wilson_ci(int(row["conversions"]), int(row["total_contacts"]))
        ci_lows.append(round(lo * 100.0, 2))
        ci_highs.append(round(hi * 100.0, 2))
    grouped["ci95_low_pct"] = ci_lows
    grouped["ci95_high_pct"] = ci_highs

    if order is not None:
        cat_order = {val: i for i, val in enumerate(order)}
        grouped["_ord"] = grouped[col].map(lambda x: cat_order.get(x, 999))
        grouped = grouped.sort_values("_ord").drop(columns=["_ord"])
    else:
        grouped = grouped.sort_values("conversion_rate_pct", ascending=False)

    records = []
    for _, row in grouped.iterrows():
        records.append(
            {
                "segment": str(row[col]),
                "total_contacts": int(row["total_contacts"]),
                "conversions": int(row["conversions"]),
                "non_conversions": int(row["total_contacts"] - row["conversions"]),
                "share_contacts_pct": round(float(row["share_contacts_pct"]), 2),
                "share_conversions_pct": round(float(row["share_conversions_pct"]), 2),
                "conversion_rate_pct": round(float(row["conversion_rate_pct"]), 2),
                "lift_vs_overall": round(float(row["lift_vs_overall"]), 2),
                "ci95_low_pct": float(row["ci95_low_pct"]),
                "ci95_high_pct": float(row["ci95_high_pct"]),
            }
        )
    return records


def main() -> None:
    raw = pd.read_csv(RAW_PATH)
    n_rows, n_cols = raw.shape

    # --- Stage 3: Profiling ---
    cat_cols = ["job", "marital", "education", "default", "housing", "loan", "contact", "month", "day_of_week", "poutcome", "y"]
    num_cols = ["age", "campaign", "pdays", "previous", "emp.var.rate", "cons.price.idx", "cons.conf.idx", "euribor3m", "nr.employed"]

    null_counts = {c: int(raw[c].isna().sum()) for c in raw.columns}
    unknown_counts = {
        c: {"count": int((raw[c] == "unknown").sum()), "pct": round(float((raw[c] == "unknown").mean() * 100.0), 2)}
        for c in cat_cols
    }

    dup_mask_excess = raw.duplicated(keep="first")
    dup_mask_all = raw.duplicated(keep=False)
    dup_excess_count = int(dup_mask_excess.sum())
    dup_all_count = int(dup_mask_all.sum())
    dup_excess_yes = int((raw.loc[dup_mask_excess, "y"] == "yes").sum())
    dedup_df = raw.loc[~dup_mask_excess].copy()

    numeric_profile = {}
    for c in num_cols:
        s = raw[c]
        q1, med, q3 = float(s.quantile(0.25)), float(s.median()), float(s.quantile(0.75))
        iqr = q3 - q1
        lower_fence = q1 - 1.5 * iqr
        upper_fence = q3 + 1.5 * iqr
        iqr_outliers = int(((s < lower_fence) | (s > upper_fence)).sum())
        numeric_profile[c] = {
            "count": int(s.count()),
            "mean": round(float(s.mean()), 4),
            "std": round(float(s.std()), 4),
            "min": round(float(s.min()), 4),
            "p25": round(q1, 4),
            "median": round(med, 4),
            "p75": round(q3, 4),
            "max": round(float(s.max()), 4),
            "skewness": round(float(s.skew()), 4),
            "iqr": round(iqr, 4),
            "iqr_lower_fence": round(lower_fence, 4),
            "iqr_upper_fence": round(upper_fence, 4),
            "iqr_outlier_count": iqr_outliers,
            "iqr_outlier_pct": round(iqr_outliers / n_rows * 100.0, 2),
        }

    # Also profile pdays excluding sentinel 999
    pdays_actual = raw.loc[raw["pdays"] != 999, "pdays"]
    pdays_actual_profile = {
        "count": int(pdays_actual.count()),
        "pct_of_total": round(float(pdays_actual.count() / n_rows * 100.0), 2),
        "sentinel_999_count": int((raw["pdays"] == 999).sum()),
        "sentinel_999_pct": round(float((raw["pdays"] == 999).mean() * 100.0), 2),
        "mean": round(float(pdays_actual.mean()), 2),
        "std": round(float(pdays_actual.std()), 2),
        "min": int(pdays_actual.min()),
        "p25": round(float(pdays_actual.quantile(0.25)), 2),
        "median": round(float(pdays_actual.median()), 2),
        "p75": round(float(pdays_actual.quantile(0.75)), 2),
        "max": int(pdays_actual.max()),
    }

    # --- Stage 4: Data Cleaning ---
    cleaned = raw.copy()
    cleaned.insert(0, "record_id", np.arange(1, len(cleaned) + 1))

    # Strip whitespace if any and standardize 'unknown' -> 'Unknown'
    for c in cat_cols:
        cleaned[c] = cleaned[c].astype(str).str.strip()
        cleaned[c] = cleaned[c].replace({"unknown": "Unknown"})

    # Standardize 'admin.' -> 'admin' in a clean label while keeping raw token rules documented
    cleaned["job_clean"] = cleaned["job"].replace({"admin.": "admin"})
    cleaned["pdays_clean"] = cleaned["pdays"].replace({999: np.nan})
    cleaned["was_previously_contacted"] = np.where(cleaned["pdays"] == 999, "No", "Yes")
    cleaned["is_exact_duplicate_profile"] = dup_mask_excess.values
    # Group size across the 20 raw columns
    group_sizes = raw.groupby(list(raw.columns), dropna=False)["y"].transform("count")
    cleaned["duplicate_profile_count"] = group_sizes.values
    cleaned["unknown_field_count"] = (cleaned[["job", "marital", "education", "default", "housing", "loan"]] == "Unknown").sum(axis=1)

    cleaned.to_csv(CLEANED_PATH, index=False)

    # --- Stage 5: Data Transformation ---
    df = cleaned.copy()
    df["y_binary"] = (df["y"] == "yes").astype(int)
    df["target_status"] = np.where(df["y_binary"] == 1, "Berlangganan", "Tidak Berlangganan")

    # Sequential campaign blocks inferred strictly from row order & contiguous month transitions
    df["campaign_block_id"] = (df["month"] != df["month"].shift()).cumsum()

    def assign_wave(block_id: int) -> str:
        if block_id <= 7:
            return "Gelombang 1 (Blok 1–7)"
        if block_id <= 17:
            return "Gelombang 2 (Blok 8–17)"
        return "Gelombang 3 (Blok 18–26)"

    df["campaign_wave"] = df["campaign_block_id"].map(assign_wave)
    df["wave_order"] = df["campaign_block_id"].map(lambda b: 1 if b <= 7 else (2 if b <= 17 else 3))

    month_order_map = {"mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}
    month_label_map = {
        "mar": "Mar", "apr": "Apr", "may": "Mei", "jun": "Jun", "jul": "Jul",
        "aug": "Agu", "sep": "Sep", "oct": "Okt", "nov": "Nov", "dec": "Des",
    }
    day_order_map = {"mon": 1, "tue": 2, "wed": 3, "thu": 4, "fri": 5}
    day_label_map = {"mon": "Senin", "tue": "Selasa", "wed": "Rabu", "thu": "Kamis", "fri": "Jumat"}

    df["month_order"] = df["month"].map(month_order_map)
    df["month_label"] = df["month"].map(month_label_map)
    df["block_label"] = df["campaign_block_id"].astype(str).str.zfill(2) + " · " + df["month_label"]
    df["day_order"] = df["day_of_week"].map(day_order_map)
    df["day_label"] = df["day_of_week"].map(day_label_map)

    # Demographic bands
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 24, 34, 44, 54, 64, 150],
        labels=["< 25", "25–34", "35–44", "45–54", "55–64", "65+"],
        right=True,
    ).astype(str)

    job_label_map = {
        "admin": "Admin",
        "blue-collar": "Blue-collar",
        "technician": "Teknisi",
        "services": "Layanan (Services)",
        "management": "Manajemen",
        "retired": "Pensiunan (Retired)",
        "entrepreneur": "Wirausaha",
        "self-employed": "Wiraswasta",
        "housemaid": "Pekerja Rumah Tangga",
        "unemployed": "Tidak Bekerja",
        "student": "Pelajar/Mahasiswa",
        "Unknown": "Tidak Diketahui",
    }
    df["job_label"] = df["job_clean"].map(job_label_map)

    edu_label_map = {
        "university.degree": "Sarjana (University)",
        "high.school": "SMA (High School)",
        "basic.9y": "Dasar 9 Tahun",
        "professional.course": "Kursus Profesional",
        "basic.4y": "Dasar 4 Tahun",
        "basic.6y": "Dasar 6 Tahun",
        "illiterate": "Tidak Sekolah",
        "Unknown": "Tidak Diketahui",
    }
    df["education_label"] = df["education"].map(edu_label_map)

    marital_label_map = {
        "married": "Menikah",
        "single": "Lajang",
        "divorced": "Cerai",
        "Unknown": "Tidak Diketahui",
    }
    df["marital_label"] = df["marital"].map(marital_label_map)

    contact_label_map = {"cellular": "Seluler (Cellular)", "telephone": "Telepon Tetap (Telephone)"}
    df["contact_label"] = df["contact"].map(contact_label_map)

    poutcome_label_map = {
        "nonexistent": "Belum Pernah (Nonexistent)",
        "failure": "Gagal Sebelumnya (Failure)",
        "success": "Sukses Sebelumnya (Success)",
    }
    df["poutcome_label"] = df["poutcome"].map(poutcome_label_map)

    # Campaign frequency bands
    df["campaign_band"] = pd.cut(
        df["campaign"],
        bins=[0, 1, 2, 3, 5, 10, 1000],
        labels=["1 Kali", "2 Kali", "3 Kali", "4–5 Kali", "6–10 Kali", "> 10 Kali"],
        right=True,
    ).astype(str)

    # Prior contact recency bands
    def pdays_band_fn(val: float) -> str:
        if pd.isna(val):
            return "Belum Pernah (999)"
        if val <= 5:
            return "0–5 Hari"
        if val <= 10:
            return "6–10 Hari"
        return "> 10 Hari"

    df["pdays_band"] = df["pdays_clean"].map(pdays_band_fn)

    # Macroeconomic regimes
    df["euribor_regime"] = pd.cut(
        df["euribor3m"],
        bins=[-1.0, 1.5, 3.5, 10.0],
        labels=["Rendah (< 1.5%)", "Menengah (1.5%–3.5%)", "Tinggi (> 3.5%)"],
        right=False,
    ).astype(str)

    df["emp_var_regime"] = np.where(
        df["emp.var.rate"] <= -1.5,
        "Kontraksi (<= -1.5)",
        np.where(df["emp.var.rate"] <= 0.5, "Netral (-1.4 s.d. 0.5)", "Ekspansi (> 0.5)"),
    )

    # Credit & loan burden combination
    def loan_profile_fn(row: pd.Series) -> str:
        if row["housing"] == "Unknown" or row["loan"] == "Unknown":
            return "Tidak Diketahui"
        if row["housing"] == "yes" and row["loan"] == "yes":
            return "KPR + Kredit Pribadi"
        if row["housing"] == "yes":
            return "KPR Saja"
        if row["loan"] == "yes":
            return "Kredit Pribadi Saja"
        return "Tanpa KPR & Kredit"

    df["loan_profile"] = df.apply(loan_profile_fn, axis=1)

    df.to_csv(TRANSFORMED_PATH, index=False)

    # --- Stage 6 & 7: EDA, Statistical Tests, Correlations, Multivariate Logistic Regression ---
    total_contacts = int(len(df))
    total_conversions = int(df["y_binary"].sum())
    total_non_conversions = total_contacts - total_conversions
    overall_cr = total_conversions / total_contacts
    overall_ci = wilson_ci(total_conversions, total_contacts)

    # Sensitivity check for exact duplicate profiles
    dedup_conv = int((dedup_df["y"] == "yes").sum())
    dedup_total = int(len(dedup_df))
    dedup_cr = dedup_conv / dedup_total

    # Segment summaries
    segments = {
        "wave": segment_summary(df, "campaign_wave", ["Gelombang 1 (Blok 1–7)", "Gelombang 2 (Blok 8–17)", "Gelombang 3 (Blok 18–26)"]),
        "euribor_regime": segment_summary(df, "euribor_regime", ["Rendah (< 1.5%)", "Menengah (1.5%–3.5%)", "Tinggi (> 3.5%)"]),
        "emp_var_regime": segment_summary(df, "emp_var_regime", ["Kontraksi (<= -1.5)", "Netral (-1.4 s.d. 0.5)", "Ekspansi (> 0.5)"]),
        "poutcome": segment_summary(df, "poutcome_label", ["Sukses Sebelumnya (Success)", "Gagal Sebelumnya (Failure)", "Belum Pernah (Nonexistent)"]),
        "contact": segment_summary(df, "contact_label", ["Seluler (Cellular)", "Telepon Tetap (Telephone)"]),
        "month": segment_summary(df, "month_label", ["Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]),
        "day_of_week": segment_summary(df, "day_label", ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]),
        "campaign_band": segment_summary(df, "campaign_band", ["1 Kali", "2 Kali", "3 Kali", "4–5 Kali", "6–10 Kali", "> 10 Kali"]),
        "pdays_band": segment_summary(df, "pdays_band", ["0–5 Hari", "6–10 Hari", "> 10 Hari", "Belum Pernah (999)"]),
        "age_group": segment_summary(df, "age_group", ["< 25", "25–34", "35–44", "45–54", "55–64", "65+"]),
        "job": segment_summary(df, "job_label"),
        "education": segment_summary(df, "education_label"),
        "marital": segment_summary(df, "marital_label"),
        "default": segment_summary(df, "default"),
        "loan_profile": segment_summary(df, "loan_profile"),
    }

    # Sequential 26 blocks summary
    block_rows = []
    for bid, g in df.groupby("campaign_block_id"):
        conv = int(g["y_binary"].sum())
        tot = int(len(g))
        lo, hi = wilson_ci(conv, tot)
        block_rows.append(
            {
                "block_id": int(bid),
                "block_label": str(g["block_label"].iloc[0]),
                "wave": str(g["campaign_wave"].iloc[0]),
                "month": str(g["month_label"].iloc[0]),
                "total_contacts": tot,
                "conversions": conv,
                "conversion_rate_pct": round(conv / tot * 100.0, 2),
                "ci95_low_pct": round(lo * 100.0, 2),
                "ci95_high_pct": round(hi * 100.0, 2),
                "avg_euribor3m": round(float(g["euribor3m"].mean()), 3),
                "avg_emp_var_rate": round(float(g["emp.var.rate"].mean()), 2),
                "avg_cons_conf_idx": round(float(g["cons.conf.idx"].mean()), 2),
                "avg_cons_price_idx": round(float(g["cons.price.idx"].mean()), 3),
                "avg_nr_employed": round(float(g["nr.employed"].mean()), 1),
            }
        )

    # Chi-square & Cramér's V tests
    chi_cols = {
        "poutcome": "poutcome",
        "euribor_regime": "euribor_regime",
        "campaign_wave": "campaign_wave",
        "month": "month",
        "contact": "contact",
        "job": "job_clean",
        "age_group": "age_group",
        "default": "default",
        "education": "education",
        "campaign_band": "campaign_band",
        "marital": "marital",
        "day_of_week": "day_of_week",
        "housing": "housing",
        "loan": "loan",
    }
    chi_results = {}
    for name, col in chi_cols.items():
        ct = pd.crosstab(df[col], df["y_binary"])
        chi2, p_val, v, dof = cramers_v(ct)
        chi_results[name] = {
            "chi2": round(chi2, 2),
            "dof": dof,
            "p_value": float(f"{p_val:.4e}"),
            "cramers_v": round(v, 4),
        }

    # Mann-Whitney U & Point-Biserial / Spearman correlations for numeric features vs y_binary
    num_tests = {}
    for col in ["age", "campaign", "previous", "emp.var.rate", "cons.price.idx", "cons.conf.idx", "euribor3m", "nr.employed"]:
        yes_vals = df.loc[df["y_binary"] == 1, col]
        no_vals = df.loc[df["y_binary"] == 0, col]
        u_stat, u_p = stats.mannwhitneyu(yes_vals, no_vals, alternative="two-sided")
        r_pb, r_p = stats.pointbiserialr(df["y_binary"], df[col])
        rho, rho_p = stats.spearmanr(df["y_binary"], df[col])
        num_tests[col] = {
            "yes_mean": round(float(yes_vals.mean()), 4),
            "yes_median": round(float(yes_vals.median()), 4),
            "no_mean": round(float(no_vals.mean()), 4),
            "no_median": round(float(no_vals.median()), 4),
            "mannwhitney_u": round(float(u_stat), 1),
            "mannwhitney_p": float(f"{u_p:.4e}"),
            "pearson_point_biserial_r": round(float(r_pb), 4),
            "spearman_rho": round(float(rho), 4),
        }

    # Correlation matrix among numeric features + y_binary
    corr_cols = ["age", "campaign", "previous", "emp.var.rate", "cons.price.idx", "cons.conf.idx", "euribor3m", "nr.employed", "y_binary"]
    corr_matrix = df[corr_cols].corr(method="pearson").round(4).to_dict()

    # Cross-segment spotlight: Euribor Regime x Contact Channel & Euribor Regime x Poutcome
    cross_euribor_contact = []
    for (reg, ch), g in df.groupby(["euribor_regime", "contact_label"]):
        conv = int(g["y_binary"].sum())
        tot = int(len(g))
        cross_euribor_contact.append(
            {
                "euribor_regime": str(reg),
                "contact_channel": str(ch),
                "total_contacts": tot,
                "conversions": conv,
                "conversion_rate_pct": round(conv / tot * 100.0, 2),
            }
        )

    cross_euribor_poutcome = []
    for (reg, po), g in df.groupby(["euribor_regime", "poutcome_label"]):
        conv = int(g["y_binary"].sum())
        tot = int(len(g))
        cross_euribor_poutcome.append(
            {
                "euribor_regime": str(reg),
                "poutcome": str(po),
                "total_contacts": tot,
                "conversions": conv,
                "conversion_rate_pct": round(conv / tot * 100.0, 2),
            }
        )

    # Multivariate logistic regression (associational odds ratios, NOT causal)
    model_features = ["age", "campaign", "previous", "emp.var.rate", "cons.price.idx", "cons.conf.idx", "euribor3m", "nr.employed"]
    cat_model_cols = ["contact", "poutcome", "job_clean", "default", "month"]
    X_num = df[model_features].copy()
    X_cat = pd.get_dummies(df[cat_model_cols], drop_first=True, dtype=float)
    X_full = pd.concat([X_num, X_cat], axis=1)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_full)
    clf = LogisticRegression(max_iter=1000, C=1.0, solver="lbfgs")
    clf.fit(X_scaled, df["y_binary"])
    probs = clf.predict_proba(X_scaled)[:, 1]
    auc = roc_auc_score(df["y_binary"], probs)

    coef_pairs = sorted(
        zip(X_full.columns, clf.coef_[0]),
        key=lambda x: abs(x[1]),
        reverse=True,
    )
    top_logreg_drivers = [
        {
            "feature": str(feat),
            "std_log_odds_coef": round(float(coef), 4),
            "odds_ratio_per_1sd": round(float(math.exp(coef)), 4),
        }
        for feat, coef in coef_pairs[:15]
    ]

    metrics = {
        "dataset_overview": {
            "raw_rows": int(n_rows),
            "raw_cols": int(n_cols),
            "cleaned_rows": int(len(cleaned)),
            "cleaned_cols": int(cleaned.shape[1]),
            "transformed_rows": int(len(df)),
            "transformed_cols": int(df.shape[1]),
            "null_counts": null_counts,
            "unknown_counts": unknown_counts,
            "exact_duplicate_excess_rows": dup_excess_count,
            "exact_duplicate_involved_rows": dup_all_count,
            "exact_duplicate_excess_yes": dup_excess_yes,
            "exact_duplicate_excess_cr_pct": round(dup_excess_yes / dup_excess_count * 100.0, 2),
            "dedup_rows": dedup_total,
            "dedup_conversions": dedup_conv,
            "dedup_conversion_rate_pct": round(dedup_cr * 100.0, 2),
        },
        "overall_kpis": {
            "total_contacts": total_contacts,
            "total_conversions": total_conversions,
            "total_non_conversions": total_non_conversions,
            "conversion_rate_pct": round(overall_cr * 100.0, 2),
            "conversion_rate_ci95_pct": [round(overall_ci[0] * 100.0, 2), round(overall_ci[1] * 100.0, 2)],
            "avg_campaign_calls": round(float(df["campaign"].mean()), 2),
            "median_campaign_calls": float(df["campaign"].median()),
            "avg_age": round(float(df["age"].mean()), 2),
            "median_age": float(df["age"].median()),
            "avg_euribor3m": round(float(df["euribor3m"].mean()), 3),
            "median_euribor3m": round(float(df["euribor3m"].median()), 3),
            "previously_contacted_count": int((df["was_previously_contacted"] == "Yes").sum()),
            "previously_contacted_pct": round(float((df["was_previously_contacted"] == "Yes").mean() * 100.0), 2),
        },
        "numeric_profile": numeric_profile,
        "pdays_actual_profile": pdays_actual_profile,
        "segments": segments,
        "sequential_blocks": block_rows,
        "chi_square_tests": chi_results,
        "numeric_tests": num_tests,
        "correlation_matrix": corr_matrix,
        "cross_euribor_contact": cross_euribor_contact,
        "cross_euribor_poutcome": cross_euribor_poutcome,
        "logistic_regression": {
            "in_sample_roc_auc": round(float(auc), 4),
            "top_15_abs_standardized_drivers": top_logreg_drivers,
        },
    }

    with open(METRICS_PATH, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2, ensure_ascii=False)

    print("Saved cleaned:", CLEANED_PATH)
    print("Saved transformed:", TRANSFORMED_PATH)
    print("Saved metrics:", METRICS_PATH)
    print(f"Overall: {total_conversions}/{total_contacts} = {overall_cr*100:.2f}% (95% CI {overall_ci[0]*100:.2f}%-{overall_ci[1]*100:.2f}%)")
    print("Logistic Regression ROC-AUC:", round(float(auc), 4))


if __name__ == "__main__":
    main()
