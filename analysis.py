"""Energy and cost calculations."""
from dataclasses import dataclass

import numpy as np
import pandas as pd

REQUIRED_COLUMNS = ["Appliance", "Power_Watts", "Hours_Per_Day"]


@dataclass
class Summary:
    """Totals for one analysis run."""
    total_kwh: float
    average_kwh: float
    daily_cost: float
    monthly_cost: float
    yearly_cost: float
    top_appliance: str
    top_percent: float


def load_appliances(path):
    """Read an appliance CSV and check it has the columns we need."""
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"{path} is missing column(s): {', '.join(missing)}")
    return df[REQUIRED_COLUMNS].copy()


def analyze(df, price_per_kwh=0.15):
    """Add energy, cost and percentage columns to df and return a Summary.

    Energy (kWh) = Power (W) x Hours / 1000
    """
    power = df["Power_Watts"].to_numpy(dtype=float)
    hours = df["Hours_Per_Day"].to_numpy(dtype=float)

    daily_kwh = power * hours / 1000
    total_kwh = np.sum(daily_kwh)

    df["Daily_Energy_kWh"] = daily_kwh
    df["Daily_Cost"] = daily_kwh * price_per_kwh
    df["Percentage_Contribution"] = daily_kwh / total_kwh * 100

    top = int(np.argmax(daily_kwh))
    daily_cost = total_kwh * price_per_kwh

    return Summary(
        total_kwh=total_kwh,
        average_kwh=np.mean(daily_kwh),
        daily_cost=daily_cost,
        monthly_cost=daily_cost * 30,
        yearly_cost=daily_cost * 365,
        top_appliance=df["Appliance"].iloc[top],
        top_percent=df["Percentage_Contribution"].iloc[top],
    )


def print_summary(summary, label=""):
    """Print a Summary to the console."""
    header = f"--- {label} ---" if label else "---"
    print(header)
    print(f"Total daily energy:      {summary.total_kwh:.2f} kWh")
    print(f"Average per appliance:   {summary.average_kwh:.2f} kWh")
    print(f"Largest contributor:     {summary.top_appliance} ({summary.top_percent:.1f}%)")
    print(f"Daily cost:              ${summary.daily_cost:.2f}")
    print(f"Monthly cost (30 days):  ${summary.monthly_cost:.2f}")
    print(f"Yearly cost (365 days):  ${summary.yearly_cost:.2f}")
