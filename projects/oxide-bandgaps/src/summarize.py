from pathlib import Path
import csv

path = Path(__file__).resolve().parents[1] / "results" / "reference-model-scores.csv"
with path.open(newline="") as data:
    rows = list(csv.DictReader(data))

for row in sorted(rows, key=lambda r: float(r['mean_cross_validation_R2_reported_in_table_2']), reverse=True):
    print(row['model'], row['mean_cross_validation_R2_reported_in_table_2'])
