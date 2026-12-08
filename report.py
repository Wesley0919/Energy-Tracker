"""PDF report generation with ReportLab."""
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (Image, PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table)

HEADER_STYLE = [
    ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
]


def _scaled_image(path, max_width=450, max_height=330):
    """Image scaled to fit the box while keeping its proportions."""
    width, height = ImageReader(str(path)).getSize()
    scale = min(max_width / width, max_height / height)
    return Image(str(path), width=width * scale, height=height * scale)


def build_report(df, summary, chart_paths, out_path, title):
    """Write a PDF with summary statistics, the appliance table and charts."""
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(str(out_path), pagesize=letter)
    elements = [Paragraph(title, styles["Title"]), Spacer(1, 12)]

    # 1. Summary statistics
    elements.append(Paragraph("1. Summary Statistics", styles["Heading2"]))
    stats = [
        ["Statistic", "Value"],
        ["Total Daily Energy Consumption", f"{summary.total_kwh:.2f} kWh"],
        ["Average Energy per Appliance", f"{summary.average_kwh:.2f} kWh"],
        ["Largest Energy Contributor",
         f"{summary.top_appliance} ({summary.top_percent:.1f}%)"],
        ["Estimated Monthly Electricity Cost", f"${summary.monthly_cost:.2f}"],
        ["Estimated Yearly Electricity Cost", f"${summary.yearly_cost:.2f}"],
    ]
    table = Table(stats, hAlign="LEFT")
    table.setStyle(HEADER_STYLE)
    elements += [table, Spacer(1, 24)]

    # 2. Appliance table
    elements.append(Paragraph("2. Appliance Energy Table", styles["Heading2"]))
    rows = [["Appliance", "Power (W)", "Hours", "Energy (kWh)",
             "Daily Cost", "% of Total"]]
    for _, r in df.iterrows():
        rows.append([
            r["Appliance"],
            f"{r['Power_Watts']:g}",
            f"{r['Hours_Per_Day']:g}",
            f"{r['Daily_Energy_kWh']:.2f}",
            f"${r['Daily_Cost']:.2f}",
            f"{r['Percentage_Contribution']:.1f}%",
        ])
    table = Table(rows, hAlign="LEFT")
    table.setStyle(HEADER_STYLE + [("FONTSIZE", (0, 0), (-1, -1), 8)])
    elements.append(table)

    # 3. Charts on their own page so the heading stays with them
    elements += [PageBreak(), Paragraph("3. Visualizations", styles["Heading2"])]
    for path in chart_paths:
        elements += [_scaled_image(path), Spacer(1, 12)]

    doc.build(elements)
