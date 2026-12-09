from pathlib import Path
import json

rows = json.loads(Path(__file__).with_name("samples.json").read_text())

sample = min(rows, key=lambda r: abs(float(r['input_V']) - 0.35))
print('Paired sweep points:', len(rows))
print('Input voltage (V):', sample['input_V'])
print('MOS output (V):', sample['MOS_output_V'])
print('FE-MOS output (V):', sample['FE_MOS_output_V'])
