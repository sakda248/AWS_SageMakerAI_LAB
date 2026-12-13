# PIM Project Journey V23
Use an existing Studio Python 3.13 (compatibility trial) kernel. Install only the packages requested by each dependency checkpoint. No terminal or custom kernel required.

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
- Step 13 — Inspect and cleanup
- Step 14 — End-of-day review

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

## SDK recovery (only if imports or image resolution fail)

Run in a notebook cell:

```python
%pip install -c requirements.txt sagemaker sagemaker-core pyarrow
```

Restart the kernel, rerun the first configuration cell, skip the installation cell and resume at the verification cell. Do not use `--no-deps`: the SDK requires dependencies including `sagemaker-core`. Use `%pip check` to inspect conflicts; if unrelated preinstalled packages conflict, consult the instructor before changing them. If pip reports a network or disk error, resolve that first. The notebook uses scikit-learn 1.6+ and NumPy 2.2+; managed training and serving retain the same 1.4-2 image. Do not deserialize those managed models locally. SDK v2 Python 3.13 is not officially advertised; use Python 3.12 if import or image verification fails. Start with fresh V23 Day 1 artifacts, because old archives lack validation-predictions.json. The legacy managed image is past its AWS support date; verify availability and use only for this workshop. SDK v3 is not a drop-in replacement for these notebooks.

## Workshop SDK
Use SageMaker SDK 2.257.9 (successfully imported in the instructor Studio environment). The v2 deprecation warning is suppressed before import; this does not disable other warnings. SDK dependencies are resolved by pip; do not use --no-deps. No migration to v3 is included.


## V12 — Shared MLflow experiment
Use the same tracking ARN and team experiment (`pim3-TEAM-churn`) all three days. Day 1 logs managed candidate evidence; Day 2 logs completed pipeline evidence from the notebook; Day 3 reuses these run IDs and logs new MLflow-format models. Keep the tracking server and its artifacts for all days; coordinate stopping/restarting dedicated infrastructure with the instructor. Install MLflow at its first use, matching the tracking server version. Open that exact server in Studio MLflow and select the team experiment. Existing V10 learners may run only the new tracking cells using saved state; do not repeat paid jobs.

## SDK v2 / v3 dependency conflict (only if reported)

This workshop uses SDK v2. If `%pip check` reports that `sagemaker-mlops` or `sagemaker-train` requires `sagemaker-core>=2.32.0`, use a dedicated workshop Studio environment. Only in that environment, and only if those v3 components are not needed by another project, run:

```python
%pip uninstall -y sagemaker-mlops sagemaker-train
%pip install -r requirements.txt
%pip check
```

Do not uninstall components from a shared environment; ask the instructor for a separate workshop kernel instead. Do not upgrade core to v2 or use `--no-deps`. Restart the kernel after package changes, rerun the first configuration cell and resume using saved state; do not repeat paid jobs. Other conflicts may require separate investigation. MLflow 3.0.0 assumes a matching managed tracking server.


Manual API test: after deployment, use Studio Endpoint Playground with the JSON examples in the notebook, then compare the SDK response.


V23: Each notebook uses short purpose-based comments and visible helper definitions. V16 removes the external helper module. Configuration, AWS clients and helper definitions are visible in notebook cells. After restart, run the relevant setup and helper definition cells again without repeating paid jobs.


V23: The first executable cell holds all editable AWS configuration. Enter the same settings each day; only project state is copied. No separate configuration file is used.

One requirements.txt lists all workshop dependencies. Normal notebook checkpoints use it as constraints (-c) and install only the requested libraries. The recovery command -r installs the complete set only if needed.


## V23 compatibility note
V23 PyArrow hotfix: install pyarrow==20.0.0 before SDK/MLflow imports. After changing packages restart the kernel and rerun initialization cells; do not repeat paid jobs. This does not resolve SDK v2/v3 or packaging conflicts. Use a dedicated compatible workshop kernel (Python 3.12 fallback) rather than modifying a shared Studio base environment. Python 3.13 remains experimental for SDK v2.
