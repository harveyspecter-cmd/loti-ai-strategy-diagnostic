"""Step 5. Build docs/index.html from the template, the app script and outputs/metrics.json."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
code = ROOT / "code"
html = (code / "template.html").read_text()
metrics = json.loads((ROOT / "outputs/metrics.json").read_text())
refs = json.loads((ROOT / "data/references.json").read_text())
desc = pd.read_csv(ROOT / "outputs/tables/descriptives.csv").rename(columns={"Unnamed: 0": "variable"})
desc = desc.where(desc.notna(), None).to_dict(orient="records")

html = (html.replace("__CHARTJS__", (code / "vendor/chart.umd.min.js").read_text())
            .replace("__METRICS__", json.dumps(metrics, separators=(",", ":"), default=float))
            .replace("__REFS__", json.dumps(refs, ensure_ascii=False))
            .replace("__DESC__", json.dumps(desc))
            .replace("__APPJS__", (code / "app.js").read_text()))
out = ROOT / "docs/index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(html)
print("wrote", out, round(len(html) / 1024), "KB")
