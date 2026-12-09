from pathlib import Path
import json

rows = json.loads(Path(__file__).with_name("samples.json").read_text())

for row in sorted(rows, key=lambda r: float(r['mean_cross_validation_R2_reported_in_table_2']), reverse=True):
    print(row['model'], row['mean_cross_validation_R2_reported_in_table_2'])
