"""Charts for the energy report."""
import matplotlib

matplotlib.use("Agg")  # draw to files, no window needed
import matplotlib.pyplot as plt  # noqa: E402


def bar_chart(df, path, title_prefix=""):
    """Daily energy use per appliance."""
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(df["Appliance"], df["Daily_Energy_kWh"], color="skyblue")
    ax.set_xlabel("Appliance")
    ax.set_ylabel("Daily Energy Usage (kWh)")
    ax.set_title(f"{title_prefix}Daily Energy Consumption per Appliance")
    ax.grid(axis="y", linestyle="--", alpha=0.7)
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def pie_chart(df, path, title_prefix="", other_below_percent=3):
    """Share of electricity cost per appliance.

    Appliances under other_below_percent are grouped into one "Other" slice
    so small slices don't pile up. Names and percentages go in the legend.
    """
    data = df.sort_values("Daily_Cost", ascending=False)
    big = data[data["Percentage_Contribution"] >= other_below_percent]
    small = data[data["Percentage_Contribution"] < other_below_percent]

    names = list(big["Appliance"])
    costs = list(big["Daily_Cost"])
    if len(small) > 0:
        names.append(f"Other ({len(small)} appliances)")
        costs.append(small["Daily_Cost"].sum())

    total = sum(costs)
    legend_labels = [f"{n} ({c / total * 100:.1f}%)" for n, c in zip(names, costs)]

    fig, ax = plt.subplots(figsize=(10, 6))
    wedges, *_ = ax.pie(
        costs,
        autopct=lambda p: f"{p:.0f}%" if p >= 8 else "",
        startangle=90,
        counterclock=False,
        pctdistance=0.7,
        wedgeprops={"edgecolor": "white", "linewidth": 1.5},
    )
    ax.legend(wedges, legend_labels, loc="center left", bbox_to_anchor=(1, 0.5),
              frameon=False)
    ax.set_title(f"{title_prefix}Electricity Cost Breakdown by Appliance")
    ax.axis("equal")
    fig.tight_layout()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
