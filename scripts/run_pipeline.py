"""
Bluestock Mutual Fund Analytics - Pipeline Runner

Run from any directory:
    python scripts/run_pipeline.py

Optional SQLite database refresh:
    python scripts/run_pipeline.py --load-database

The database option creates a timestamped backup of bluestock_mf.db
before running load_database.py, because that script clears and reloads
the database tables.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROJECT_DIR / "scripts"
RAW_DIR = PROJECT_DIR / "data" / "raw"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"
REPORTS_DIR = PROJECT_DIR / "reports"

# All ten cleaning scripts use the matching raw CSV files and create
# their cleaned versions in data/processed.
CLEANING_SCRIPTS = [
    "clean_fund_master.py",
    "clean_nav_history.py",
    "clean_aum_by_fund_house.py",
    "clean_monthly_sip_inflows.py",
    "clean_category_inflows.py",
    "clean_industry_folio_count.py",
    "clean_scheme_performance.py",
    "clean_investor_transactions.py",
    "clean_portfolio_holdings.py",
    "clean_benchmark_indices.py",
]


def run_script(script_name: str) -> None:
    """Run one project script in a separate Python process."""
    script_path = SCRIPTS_DIR / script_name

    if not script_path.is_file():
        raise FileNotFoundError(f"Required script not found: {script_path}")

    print(f"\n{'=' * 72}")
    print(f"RUNNING: {script_name}")
    print("=" * 72)

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=PROJECT_DIR,
        check=True,
    )

    print(f"\nSUCCESS: {script_name}")


def check_raw_files() -> None:
    """Check that every raw CSV expected by the cleaning scripts exists."""
    expected_files = [
        "01_fund_master.csv",
        "02_nav_history.csv",
        "03_aum_by_fund_house.csv",
        "04_monthly_sip_inflows.csv",
        "05_category_inflows.csv",
        "06_industry_folio_count.csv",
        "07_scheme_performance.csv",
        "08_investor_transactions.csv",
        "09_portfolio_holdings.csv",
        "10_benchmark_indices.csv",
    ]

    missing = [name for name in expected_files if not (RAW_DIR / name).is_file()]

    if missing:
        formatted = "\n".join(f"  - {name}" for name in missing)
        raise FileNotFoundError(
            "The following required raw CSV files are missing from "
            f"{RAW_DIR}:\n{formatted}"
        )


def backup_database() -> None:
    """Back up the existing SQLite database before it is refreshed."""
    database_path = PROJECT_DIR / "bluestock_mf.db"

    if not database_path.exists():
        print("\nNo existing bluestock_mf.db found; no backup is needed.")
        return

    backup_dir = PROJECT_DIR / "backups"
    backup_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = backup_dir / f"bluestock_mf_backup_{timestamp}.db"
    shutil.copy2(database_path, backup_path)

    print(f"\nDatabase backup created: {backup_path}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run the Bluestock Mutual Fund Analytics pipeline."
    )
    parser.add_argument(
        "--load-database",
        action="store_true",
        help=(
            "Refresh bluestock_mf.db after cleaning. The existing database "
            "is backed up first."
        ),
    )
    args = parser.parse_args()

    print("=" * 72)
    print("BLUESTOCK MUTUAL FUND ANALYTICS PIPELINE")
    print("=" * 72)
    print(f"Project folder: {PROJECT_DIR}")

    try:
        check_raw_files()
        PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)

        print("\nSTEP 1: Cleaning the 10 raw datasets")
        for script_name in CLEANING_SCRIPTS:
            run_script(script_name)

        if args.load_database:
            print("\nSTEP 2: Refreshing the SQLite database")
            backup_database()
            run_script("load_database.py")
        else:
            print(
                "\nSTEP 2: Database refresh skipped. "
                "Use --load-database to refresh it (with a backup)."
            )

        print("\nSTEP 3: Running performance analytics")
        run_script("performance_analytics.py")

        print("\nSTEP 4: Running the fund recommender")
        run_script("recommender.py")

        print("\n" + "=" * 72)
        print("PIPELINE COMPLETED SUCCESSFULLY")
        print("=" * 72)
        print(f"Processed datasets: {PROCESSED_DIR}")
        print(f"Reports:            {REPORTS_DIR}")
        return 0

    except subprocess.CalledProcessError as exc:
        print(
            f"\nPIPELINE STOPPED: {exc.cmd} returned exit code {exc.returncode}.",
            file=sys.stderr,
        )
        print("Fix the error above, then run the pipeline again.", file=sys.stderr)
        return exc.returncode or 1
    except Exception as exc:
        print(f"\nPIPELINE STOPPED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
