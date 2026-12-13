import argparse, os, json
from pathlib import Path
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score, accuracy_score

p = argparse.ArgumentParser()
p.add_argument('--n-estimators', type=int, default=50)
a = p.parse_args()
train = pd.read_csv(Path(os.environ['SM_CHANNEL_TRAIN'])/'train.csv')
val = pd.read_csv(Path(os.environ['SM_CHANNEL_VALIDATION'])/'validation.csv')
model = RandomForestClassifier(n_estimators=a.n_estimators, random_state=42)
model.fit(train.drop(columns='outcome'), train.outcome)
y = model.predict(val.drop(columns='outcome'))
metrics = {
    'f1': f1_score(val.outcome, y, zero_division=0),
    'accuracy': accuracy_score(val.outcome, y)
}
for k,v in metrics.items(): print(f'{k}={v:.6f}', flush=True)
path = Path(os.environ['SM_MODEL_DIR']); path.mkdir(parents=True, exist_ok=True)
joblib.dump(model, path/'model.joblib')
(path/'metrics.json').write_text(json.dumps(metrics))

# Store validation labels for evaluation without cross-version model loading.
(path / "validation-predictions.json").write_text(json.dumps(y.tolist()))
