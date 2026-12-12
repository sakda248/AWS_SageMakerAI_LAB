# PIM Project Journey V4
Open Day_1_MLOps.ipynb. Follow the project roadmap, preserve state and S3 artifacts.

- Step 01 — Studio notebook setup
- Step 02 — Connect AWS
- Step 03 — Store and preprocess customer data
- Step 04 — Train, predict and evaluate a local baseline
- Step 05 — Exercise 1 — Retention model selection
- Step 06 — Train two cloud candidates
- Step 07 — Predict using saved cloud models
- Step 08 — Evaluate, record metrics and compare candidates
- Step 09 — Record metrics, register and approve the selected model
- Step 10 — Deploy the approved version
- Step 11 — Test the deployed churn service
- Step 12 — Exercise 2 — Serve the retention team
- Step 13 — Hyperparameter tuning
- Step 14 — Inspect and cleanup
- Step 15 — End-of-day review

### Connection to our previous MLflow lab
The previous lab separated `preprocess.py`, `train.py`, `predict.py` and `evaluate.py`. We keep those responsibilities visible here, but use notebook cells to control them. The customer churn dataset is retained (the old MLflow lab used student outcomes). The remote worker scripts remain internal; do not execute them manually.

| Previous operation | Project responsibility |
|---|---|
| preprocess.py | Prepare data and preserve splits in S3 |
| train.py | Fit candidates and save model artifacts |
| predict.py | Load a saved model and generate predictions |
| evaluate.py | Compare predictions with known labels and record metrics |
| MLflow comparison / registry | Select a model using evidence and register a version |
| Serving | Deliver the approved model through an endpoint |

Live AWS dry run required.
