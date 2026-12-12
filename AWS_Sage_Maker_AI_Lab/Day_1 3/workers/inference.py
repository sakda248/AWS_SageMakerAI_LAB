import os, json, joblib
import pandas as pd
FEATURES=['tenure_months','monthly_spend','support_tickets','days_since_login']
def model_fn(model_dir): return joblib.load(os.path.join(model_dir,'model.joblib'))
def input_fn(body,content_type):
    if content_type.split(';')[0]=='application/json':
        return pd.DataFrame(json.loads(body),columns=FEATURES)
    if content_type.split(';')[0]=='text/csv':
        from io import StringIO
        return pd.read_csv(
            StringIO(body.decode() if isinstance(body,bytes) else body),
            header=None,
            names=FEATURES
        )
    raise ValueError('Unsupported content type')
def predict_fn(data,model): return model.predict(data).tolist()
def output_fn(prediction,accept): return json.dumps(prediction), 'application/json'
