import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset
from pathlib import Path

reference = pd.read_csv("data/reference.csv")
current = pd.read_csv("data/current_drifted.csv")

# Exclude customer ID and target from drift analysis
excluded = ["customer_id", "churn"]
reference = reference.drop(columns=excluded)
current = current.drop(columns=excluded)

report = Report([
    DataDriftPreset()
])

result = report.run(
    reference_data=reference,
    current_data=current
)

Path("reports").mkdir(exist_ok=True)
result.save_html("reports/drift_report.html")

print("Data Drift Report generated successfully!")
print("Reference rows:", len(reference))
print("Current rows:", len(current))
print("Report: reports/drift_report.html")
