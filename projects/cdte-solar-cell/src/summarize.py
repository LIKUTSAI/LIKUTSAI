from pathlib import Path
import csv

path = Path(__file__).resolve().parents[1] / "results" / "b0-jv.csv"
with path.open(newline="") as data:
    rows = list(csv.DictReader(data))

peak = max(rows, key=lambda r: float(r['power_mW_cm2']))
print('Sweep points:', len(rows))
print('Sampled maximum power (mW/cm²):', peak['power_mW_cm2'])
print('Sampled maximum-power voltage (V):', peak['voltage_V'])
