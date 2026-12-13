# AWS source mapping and optional instructor demos

- AWS sample: https://github.com/aws-samples/amazon-sagemaker-from-idea-to-production (master branch, reviewed 10 Dec 2026). 00-start-here, 01-idea-development and 02-sagemaker-containers map to Day 1. 03-sagemaker-pipeline maps to Day 2. 04-deployment-and-monitoring and 05-templatize-deployment map to Day 3 conceptual discussion. AWS's 99-clean-up applies to the original AWS resources, not this adapted package.
- AWS workshop: https://catalog.workshops.aws/mlops-from-idea-to-production/en-US#workshop-content (JavaScript-only page could not be read directly; GitHub README provides the workshop sequence).
- AWS end-to-end: https://github.com/aws-samples/sagemaker-end-to-end-workshop (sections 0–6: setup, preparation, modeling, evaluation, deployment, monitoring, pipelines). Uses XGBoost and different churn dataset; use as supplemental reading, not another mandatory project.
- SageMaker Pipelines: https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines-overview.html
- SDK v2 pipeline: https://sagemaker.readthedocs.io/en/v2.214.3/amazon_sagemaker_model_building_pipeline.html
- MLflow client setup: https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-track-experiments.html
- MLflow registration sync: https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-track-experiments-model-registration.html
- Optional instructor-only CI/CD demonstration: https://github.com/aws-samples/amazon-sagemaker-from-idea-to-production/blob/master/05-templatize-deployment.ipynb and additional-topics in that repo. Do not execute its provisioning steps inside the adapted v2 kernel. Full AWS project creation needs separate permissions and resources. Other optional ideas: A/B variants, BYOC, Model Monitor schedule and automatic MLflow registry synchronization (not implemented in this package).

One requirements.txt lists all workshop dependencies. Normal notebook checkpoints use it as constraints (-c) and install only the requested libraries. The recovery command -r installs the complete set only if needed.


## V23 compatibility note
V23 PyArrow hotfix: install pyarrow==20.0.0 before SDK/MLflow imports. After changing packages restart the kernel and rerun initialization cells; do not repeat paid jobs. This does not resolve SDK v2/v3 or packaging conflicts. Use a dedicated compatible workshop kernel (Python 3.12 fallback) rather than modifying a shared Studio base environment. Python 3.13 remains experimental for SDK v2.
