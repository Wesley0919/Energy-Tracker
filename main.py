"""Run the household energy analysis from the command line.

Examples:
    python main.py
    python main.py --data data/energy_usage.csv --extra data/extra_appliances.csv
    python main.py --price 0.13
"""
import argparse
from pathlib import Path

import pandas as pd

from energy_tracker.analysis import analyze, load_appliances, print_summary
from energy_tracker.plots import bar_chart, pie_chart
from energy_tracker.report import build_report


def run(df, price, out_dir, name, title, title_prefix=""):
    """Analyze one dataset, save its charts and build its PDF report."""
    summary = analyze(df, price)
    print_summary(summary, title)

    bar_path = out_dir / f"{name}_energy_bar.png"
    pie_path = out_dir / f"{name}_cost_pie.png"
    bar_chart(df, bar_path, title_prefix)
    pie_chart(df, pie_path, title_prefix)

    pdf_path = out_dir / f"{name}.pdf"
    build_report(df, summary, [bar_path, pie_path], pdf_path, title)
    print(f"Report saved: {pdf_path}\n")


def main():
    parser = argparse.ArgumentParser(description="Household energy consumption analysis")
    parser.add_argument("--data", default="data/energy_usage.csv",
                        help="appliance CSV (Appliance, Power_Watts, Hours_Per_Day)")
    parser.add_argument("--extra", default="data/extra_appliances.csv",
                        help="extra appliances to add for the extended report")
    parser.add_argument("--price", type=float, default=0.15,
                        help="electricity price in $/kWh (default 0.15)")
    parser.add_argument("--out", default="output", help="folder for charts and PDFs")
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    base = load_appliances(args.data)
    run(base.copy(), args.price, out_dir, "energy_report",
        "Household Energy Consumption Analysis Report")

    if args.extra and Path(args.extra).exists():
        extended = pd.concat([base, load_appliances(args.extra)], ignore_index=True)
        run(extended, args.price, out_dir, "energy_report_extended",
            "Household Energy Consumption Analysis Report (Extended)", "Updated ")


if __name__ == "__main__":
    main()
