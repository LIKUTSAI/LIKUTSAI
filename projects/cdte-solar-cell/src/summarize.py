from pathlib import Path
import json

rows = json.loads(Path(__file__).with_name("samples.json").read_text())

peak = max(rows, key=lambda r: float(r['power_mW_cm2']))
print('Sweep points:', len(rows))
print('Sampled maximum power (mW/cm²):', peak['power_mW_cm2'])
print('Sampled maximum-power voltage (V):', peak['voltage_V'])
