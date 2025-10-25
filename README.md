# RedBlue-Lite — Beginner Red/Blue Playground

Lightweight, safe lab combining offensive and defensive basics.

## Quickstart (local)
1. Create venv and install deps:
```bash
python -m venv .venv
source .venv/bin/activate   # or .\.venv\Scripts\activate on Windows
pip install -r requirements.txt
```
2. Start the vulnerable app:
```bash
python app/app.py
```
3. In another terminal, start the detector:
```bash
python defense/detector.py --log app/access.log --out alerts.json
```
4. Run the demo scenario (recon -> exploit -> beacon):
```bash
python orchestration/scenario_runner.py --run demo1
```
5. Evaluate detection (after scenario finishes):
```bash
python orchestration/evaluate.py --run demo1 --alerts alerts.json --runs runs/
```
