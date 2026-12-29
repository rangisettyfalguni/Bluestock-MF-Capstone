
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

def recommend_funds(risk_appetite):

    risk_mapping = {
        "Low": ["Low"],
        "Moderate": ["Low", "Moderate"],
        "High": ["High", "Moderately High", "Very High"]
    }

    risk_appetite = risk_appetite.title()

    if risk_appetite not in risk_mapping:
        raise ValueError("Enter Low, Moderate, or High.")

    fund_master = pd.read_csv(DATA_DIR / "fund_master.csv")
    scorecard = pd.read_csv(REPORT_DIR / "fund_scorecard.csv")

    data = fund_master[
        ["amfi_code", "risk_category"]
    ].merge(
        scorecard[["amfi_code", "scheme_name", "sharpe_ratio"]],
        on="amfi_code",
        how="inner"
    )

    eligible = data[
        data["risk_category"].isin(risk_mapping[risk_appetite])
    ].dropna(subset=["sharpe_ratio"])

    return eligible.sort_values(
        "sharpe_ratio", ascending=False
    ).head(3)[
        ["scheme_name", "risk_category", "sharpe_ratio"]
    ]


if __name__ == "__main__":

    print("EDUCATIONAL MUTUAL FUND RECOMMENDER")
    print("Not personalized investment advice.")

    for appetite in ["Low", "Moderate", "High"]:
        print(f"\\nTop 3 results for {appetite} risk appetite:")
        print(recommend_funds(appetite).to_string(index=False))
