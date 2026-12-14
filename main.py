import csv, json
from pathlib import Path
from electraplan import three_phase_current, voltage_drop_percent, transformer_loading_percent

BASE = Path(__file__).parent
d = json.loads((BASE/'data/design.json').read_text(encoding='utf-8'))
out = BASE/'output'
out.mkdir(exist_ok=True)
rows = []
total_kw = 0
for x in d['loads']:
    kw = x['rating_kw'] * x['quantity']
    total_kw += kw
    current = three_phase_current(x['rating_kw'], d['supply_voltage_v'], d['power_factor'])
    vd = voltage_drop_percent(current, x['cable_length_m'], d['supply_voltage_v'], x['resistance_ohm_km'], x['reactance_ohm_km'], d['power_factor'])
    rows.append({'load':x['name'],'quantity':x['quantity'],'connected_kw':kw,'design_current_a':round(current,2),'cable_area_mm2':x['cable_area_mm2'],'cable_length_m':x['cable_length_m'],'voltage_drop_percent':round(vd,2)})
with (out/'load_and_cable_schedule.csv').open('w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)
with (out/'boq.csv').open('w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['item','quantity','unit'])
    w.writerow(['Cable (by listed route lengths)',sum(x['cable_length_m']*x['quantity'] for x in d['loads']),'m'])
    w.writerow(['Loads',sum(x['quantity'] for x in d['loads']),'nos'])
    w.writerow(['Connected load',round(total_kw,2),'kW'])
print('Transformer loading: %.1f%%' % transformer_loading_percent(total_kw,d['power_factor'],d['transformer_kva']))
print(f'Generated outputs in {out}')