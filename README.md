# Household Energy Analysis Tool

Estimates how much electricity each household appliance uses and what it costs, then generates charts and a formatted PDF report. Rerun it with a different appliance list or electricity price and every number, chart and report updates.

## What it does

1. Loads appliance data from a CSV (`Appliance`, `Power_Watts`, `Hours_Per_Day`)
2. Computes daily energy per appliance: **Energy (kWh) = Power (W) × Hours ÷ 1000**
3. Calculates daily, monthly and yearly cost, plus each appliance's share of the total
4. Saves a bar chart of energy use and a pie chart of cost share
5. Builds a PDF report with summary statistics, an appliance table and the charts
6. Optionally adds extra appliances and produces a second, extended report for comparison

## Project structure

```
energy-tracker/
├── main.py                    # command-line entry point
├── energy_tracker/
│   ├── analysis.py            # loading data, energy and cost calculations
│   ├── plots.py               # bar and pie charts (Matplotlib)
│   └── report.py              # PDF report (ReportLab)
├── data/
│   ├── sample_appliances.csv  # small example dataset
│   └── extra_appliances.csv   # appliances added for the extended report
└── requirements.txt
```

## How to run

```bash
pip install -r requirements.txt
python main.py --data data/sample_appliances.csv
```

Options:

| Option    | Default                        | Meaning                                  |
| --------- | ------------------------------ | ---------------------------------------- |
| `--data`  | `data/energy_usage.csv`        | appliance CSV to analyze                 |
| `--extra` | `data/extra_appliances.csv`    | appliances to add for the extended report |
| `--price` | `0.15`                         | electricity price in $/kWh               |
| `--out`   | `output`                       | folder for the charts and PDFs           |

Results are written to `output/`: `energy_report.pdf`, `energy_report_extended.pdf` and the chart images.

## Built with

Python · NumPy · pandas · Matplotlib · ReportLab
