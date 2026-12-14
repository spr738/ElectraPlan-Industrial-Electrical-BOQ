# ElectraPlan — Industrial Electrical Design & BOQ Automation

A calculation-first Python utility for preliminary LV distribution design. It calculates three-phase full-load current, cable voltage drop using entered design data, transformer loading, and a consolidated material BOQ.

## Run on Windows
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```
Change `data/design.json` to model a different installation. Results are exported to `output/`.

## Tests
```powershell
python -m unittest discover -s tests
```

## Engineering notes
Cable ampacity, derating, fault withstand, protective-device coordination, earthing, harmonics, and installation method must be verified against applicable standards and manufacturer data. This tool is a preliminary study aid, not an approved electrical design.