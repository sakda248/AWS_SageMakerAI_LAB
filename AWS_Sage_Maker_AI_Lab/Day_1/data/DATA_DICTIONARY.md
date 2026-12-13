# Customer Churn dataset

360 **synthetic** customer records generated with a fixed random seed. Binary label `outcome`: **1 = churn**, **0 = retained**.

| Column | Type | Approximate range |
|---|---|---|
| `tenure_months` | integer | 1–60 |
| `monthly_spend` | decimal | 20–120 |
| `support_tickets` | integer | 0–7 |
| `days_since_login` | integer | 0–60 |
| `outcome` | integer | 0/1 |

The target was generated stochastically based on the features. No real customers, accounts, or personal information are included. These examples are only for teaching model pipelines, not for customer decisions.

One requirements.txt lists all workshop dependencies. Normal notebook checkpoints use it as constraints (-c) and install only the requested libraries. The recovery command -r installs the complete set only if needed.


## V23 compatibility note
V23 PyArrow hotfix: install pyarrow==20.0.0 before SDK/MLflow imports. After changing packages restart the kernel and rerun initialization cells; do not repeat paid jobs. This does not resolve SDK v2/v3 or packaging conflicts. Use a dedicated compatible workshop kernel (Python 3.12 fallback) rather than modifying a shared Studio base environment. Python 3.13 remains experimental for SDK v2.
