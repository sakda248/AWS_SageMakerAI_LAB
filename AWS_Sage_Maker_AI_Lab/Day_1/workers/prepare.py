from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

def split(source, output):
    df = pd.read_csv(source)
    train, rest = train_test_split(
        df,
        test_size=.40,
        random_state=42,
        stratify=df.outcome
    )
    val, test = train_test_split(
        rest,
        test_size=.50,
        random_state=42,
        stratify=rest.outcome
    )
    for name, frame in [('train', train), ('validation', val), ('test', test)]:
        folder = Path(output) / name
        folder.mkdir(parents=True, exist_ok=True)
        frame.to_csv(folder / f'{name}.csv', index=False)

if __name__ == '__main__':
    split('/opt/ml/processing/input/customer_churn.csv', '/opt/ml/processing')
