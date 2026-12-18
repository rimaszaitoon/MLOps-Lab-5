import csv
import random
from pathlib import Path

random.seed(42)

SOURCE = Path.home() / "MLOps-Lab-2/data/churn_v1.csv"
OUTPUT = Path("data")

OUTPUT.mkdir(exist_ok=True)

with SOURCE.open("r", newline="") as file:
    rows = list(csv.DictReader(file))

# Keep an unchanged reference copy
reference = [row.copy() for row in rows]

# Create simulated production data with drift
current = []

for row in rows:
    shifted = row.copy()

    shifted["tenure_months"] = str(
        max(0, int(float(row["tenure_months"]) * 0.6))
    )

    shifted["monthly_charges"] = str(
        round(float(row["monthly_charges"]) * 1.25, 2)
    )

    current.append(shifted)

# Change 30% of contracts to month-to-month
sample_size = int(len(current) * 0.30)

for index in random.sample(range(len(current)), sample_size):
    current[index]["contract"] = "month-to-month"

def save_csv(path, data):
    with path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

save_csv(OUTPUT / "reference.csv", reference)
save_csv(OUTPUT / "current_drifted.csv", current)

print(f"Reference rows: {len(reference)}")
print(f"Drifted rows: {len(current)}")
print("Generated reference.csv and current_drifted.csv")
