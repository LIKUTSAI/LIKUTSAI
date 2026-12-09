from pathlib import Path
import csv

path = Path(__file__).resolve().parents[1] / "results" / "inverter-vtc.csv"
with path.open(newline="") as data:
    rows = list(csv.DictReader(data))

sample = min(rows, key=lambda r: abs(float(r['input_V']) - 0.35))
print('Paired sweep points:', len(rows))
print('Input voltage (V):', sample['input_V'])
print('MOS output (V):', sample['MOS_output_V'])
print('FE-MOS output (V):', sample['FE_MOS_output_V'])
