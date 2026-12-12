import json, tarfile, joblib, pandas as pd
from pathlib import Path
from sklearn.metrics import f1_score, accuracy_score
# Read only the expected member from our own training artifact; never unpack arbitrary archives.
with tarfile.open('/opt/ml/processing/model/model.tar.gz') as t:
    member = next(m for m in t.getmembers() if m.name.lstrip('./') == 'model.joblib')
    with t.extractfile(member) as f:
        model = joblib.load(f)
val = pd.read_csv('/opt/ml/processing/validation/validation.csv')
y = model.predict(val.drop(columns='outcome'))
metrics = {
    'f1': f1_score(val.outcome, y, zero_division=0),
    'accuracy': accuracy_score(val.outcome, y)
}
out = Path('/opt/ml/processing/evaluation'); out.mkdir(parents=True, exist_ok=True)
(out/'evaluation.json').write_text(json.dumps(metrics))
print(metrics)
