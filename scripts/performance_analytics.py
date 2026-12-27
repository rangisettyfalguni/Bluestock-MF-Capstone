import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress
from pathlib import Path

# ==========================================
# 1. LOAD DATA
# ==========================================

BASE = Path(__file__).resolve().parent.parent

nav = pd.read_csv(BASE / "data/processed/nav_history.csv")
bench = pd.read_csv(BASE / "data/processed/benchmark_indices.csv")
funds = pd.read_csv(BASE / "data/processed/fund_master.csv")

nav["date"] = pd.to_datetime(nav["date"])
bench["date"] = pd.to_datetime(bench["date"])

nav = nav.sort_values(["amfi_code", "date"])

# Fund name mapping
fund_names = funds.set_index("amfi_code")["scheme_name"].to_dict()

# Daily returns
nav["daily_return"] = nav.groupby("amfi_code")["nav"].pct_change()

# Benchmark daily returns
bench = bench.sort_values(["index_name", "date"])
bench["daily_return"] = bench.groupby("index_name")["close_value"].pct_change()

print("Daily returns calculated.")
print("Number of funds:", nav["amfi_code"].nunique())

# ==========================================
# 2. CAGR CALCULATION
# ==========================================

latest_date = nav["date"].max()

cagr_records = []

for code, group in nav.groupby("amfi_code"):

    group = group.sort_values("date")
    end_nav = group.iloc[-1]["nav"]
    end_date = group.iloc[-1]["date"]

    result = {
        "amfi_code": code,
        "scheme_name": fund_names.get(code, str(code))
    }

    for years in [1, 3, 5]:

        target_date = end_date - pd.DateOffset(years=years)

        available = group[group["date"] <= target_date]

        if len(available) == 0:
            result[f"cagr_{years}yr_pct"] = np.nan
            continue

        start = available.iloc[-1]

        actual_years = (end_date - start["date"]).days / 365.25

        if actual_years < years - 0.03:
            result[f"cagr_{years}yr_pct"] = np.nan
        else:
            cagr = (
                (end_nav / start["nav"]) ** (1 / actual_years) - 1
            ) * 100

            result[f"cagr_{years}yr_pct"] = cagr

    cagr_records.append(result)

cagr_df = pd.DataFrame(cagr_records)

# ==========================================
# 3. SHARPE AND SORTINO RATIOS
# ==========================================

RF_ANNUAL = 0.065
TRADING_DAYS = 252

rf_daily = (1 + RF_ANNUAL) ** (1 / TRADING_DAYS) - 1

risk_records = []

for code, group in nav.groupby("amfi_code"):

    returns = group["daily_return"].dropna()

    excess_returns = returns - rf_daily

    volatility = returns.std()

    sharpe = (
        excess_returns.mean() / volatility * np.sqrt(TRADING_DAYS)
        if volatility > 0 else np.nan
    )

    downside = returns[returns < 0]

    downside_deviation = np.sqrt(np.mean(downside ** 2))

    sortino = (
        excess_returns.mean() / downside_deviation * np.sqrt(TRADING_DAYS)
        if downside_deviation > 0 else np.nan
    )

    risk_records.append({
        "amfi_code": code,
        "sharpe_ratio": sharpe,
        "sortino_ratio": sortino
    })

risk_df = pd.DataFrame(risk_records)

# ==========================================
# 4. ALPHA AND BETA
# ==========================================

nifty = bench[bench["index_name"] == "NIFTY100"][
    ["date", "daily_return"]
].rename(columns={"daily_return": "market_return"})

alpha_records = []

for code, group in nav.groupby("amfi_code"):

    merged = pd.merge(
        group[["date", "daily_return"]],
        nifty,
        on="date",
        how="inner"
    ).dropna()

    if len(merged) < 30:
        alpha_records.append({
            "amfi_code": code,
            "alpha_annual_pct": np.nan,
            "beta": np.nan,
            "r_squared": np.nan
        })
        continue

    regression = linregress(
        merged["market_return"],
        merged["daily_return"]
    )

    alpha_records.append({
        "amfi_code": code,
        "alpha_annual_pct": regression.intercept * 252 * 100,
        "beta": regression.slope,
        "r_squared": regression.rvalue ** 2
    })

alpha_df = pd.DataFrame(alpha_records)

# ==========================================
# 5. MAXIMUM DRAWDOWN
# ==========================================

drawdown_records = []

for code, group in nav.groupby("amfi_code"):

    group = group.sort_values("date").copy()

    group["running_max"] = group["nav"].cummax()

    group["drawdown"] = (
        group["nav"] / group["running_max"] - 1
    )

    trough_index = group["drawdown"].idxmin()
    trough = group.loc[trough_index]

    peak_data = group.loc[:trough_index]
    peak = peak_data.loc[peak_data["nav"].idxmax()]

    drawdown_records.append({
        "amfi_code": code,
        "max_drawdown_pct": trough["drawdown"] * 100,
        "drawdown_peak_date": peak["date"],
        "drawdown_trough_date": trough["date"]
    })

dd_df = pd.DataFrame(drawdown_records)

# ==========================================
# 6. COMBINE ALL METRICS
# ==========================================

scorecard = (
    cagr_df
    .merge(risk_df, on="amfi_code")
    .merge(alpha_df, on="amfi_code")
    .merge(dd_df, on="amfi_code")
)

scorecard["expense_ratio_pct"] = scorecard["amfi_code"].map(
    funds.set_index("amfi_code")["expense_ratio_pct"]
)

# ==========================================
# 7. FUND SCORECARD (0-100)
# ==========================================

# Higher percentile rank = better performance

scorecard["return_rank"] = scorecard["cagr_3yr_pct"].rank(pct=True) * 100
scorecard["sharpe_rank"] = scorecard["sharpe_ratio"].rank(pct=True) * 100
scorecard["alpha_rank"] = scorecard["alpha_annual_pct"].rank(pct=True) * 100

scorecard["expense_rank"] = (
    scorecard["expense_ratio_pct"].rank(ascending=False, pct=True) * 100
)

scorecard["drawdown_rank"] = (
    scorecard["max_drawdown_pct"].rank(pct=True) * 100
)

scorecard["fund_score"] = (
    0.30 * scorecard["return_rank"]
    + 0.25 * scorecard["sharpe_rank"]
    + 0.20 * scorecard["alpha_rank"]
    + 0.15 * scorecard["expense_rank"]
    + 0.10 * scorecard["drawdown_rank"]
)

scorecard = scorecard.sort_values(
    "fund_score", ascending=False
)

scorecard["rank"] = range(1, len(scorecard) + 1)

# ==========================================
# 8. BENCHMARK COMPARISON
# ==========================================

top5 = scorecard.head(5)["amfi_code"].tolist()

comparison_start = latest_date - pd.DateOffset(years=3)

chart_data = {}

for code in top5:

    group = nav[
        (nav["amfi_code"] == code)
        & (nav["date"] >= comparison_start)
    ].sort_values("date")

    if len(group) > 1:
        cumulative = (1 + group["daily_return"].fillna(0)).cumprod() * 100

        chart_data[fund_names.get(code, str(code))] = pd.Series(
            cumulative.values,
            index=group["date"]
        )

tracking_records = []

for benchmark_name in ["NIFTY50", "NIFTY100"]:

    benchmark = bench[
        (bench["index_name"] == benchmark_name)
        & (bench["date"] >= comparison_start)
    ][["date", "daily_return"]].rename(
        columns={"daily_return": "benchmark_return"}
    )

    benchmark = benchmark.dropna()

    if not benchmark.empty:
        cumulative = (
            (1 + benchmark["benchmark_return"]).cumprod() * 100
        )

        chart_data[benchmark_name] = pd.Series(
            cumulative.values,
            index=benchmark["date"]
        )

    for code in top5:

        group = nav[
            (nav["amfi_code"] == code)
            & (nav["date"] >= comparison_start)
        ][["date", "daily_return"]]

        merged = pd.merge(
            group,
            benchmark,
            on="date",
            how="inner"
        ).dropna()

        tracking_error = (
            (merged["daily_return"] - merged["benchmark_return"]).std()
            * np.sqrt(252) * 100
            if len(merged) > 1 else np.nan
        )

        tracking_records.append({
            "amfi_code": code,
            "scheme_name": fund_names.get(code, str(code)),
            "benchmark": benchmark_name,
            "tracking_error_pct": tracking_error
        })

tracking_df = pd.DataFrame(tracking_records)

# Plot chart
plt.figure(figsize=(14, 7))

for name, series in chart_data.items():
    plt.plot(series.index, series.values, label=name)

plt.title("Top 5 Mutual Funds vs Nifty 50 and Nifty 100 (3 Years)")
plt.xlabel("Date")
plt.ylabel("Growth of 100")
plt.legend()
plt.grid(True)
plt.tight_layout()

reports = BASE / "reports"
reports.mkdir(exist_ok=True)

plt.savefig(reports / "benchmark_comparison.png", dpi=300)
plt.close()

# ==========================================
# 9. SAVE DELIVERABLES
# ==========================================

scorecard.to_csv(
    reports / "fund_scorecard.csv", index=False
)

alpha_df.to_csv(
    reports / "alpha_beta.csv", index=False
)

cagr_df.to_csv(
    reports / "cagr_comparison.csv", index=False
)

tracking_df.to_csv(
    reports / "tracking_error.csv", index=False
)

# ==========================================
# 10. SUMMARY
# ==========================================

print("\nPERFORMANCE ANALYTICS COMPLETED!")

print("\nTOP 5 FUNDS:")
print(
    scorecard[
        ["rank", "scheme_name", "cagr_3yr_pct",
         "sharpe_ratio", "fund_score"]
    ].head(5).to_string(index=False)
)

print("\nDELIVERABLES SAVED IN reports/")
print("fund_scorecard.csv")
print("alpha_beta.csv")
print("cagr_comparison.csv")
print("tracking_error.csv")
print("benchmark_comparison.png")

print("\n5-Year CAGR availability:")
print(cagr_df["cagr_5yr_pct"].notna().sum(), "of 40 funds")