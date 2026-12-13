# Part 0 — AWS infrastructure setup (Studio only)
Complete before Day 1 (13 Dec 2026). All three days use SageMaker AI Studio JupyterLab. No standalone EC2, SSH or access keys. In a shared account the instructor performs administrative steps; students use assigned profiles. In individual sandbox accounts the account administrator may perform these steps. Never use production accounts or root credentials for labs.

## 00.1 Account and region
Sign in to https://console.aws.amazon.com/ with an authorized identity. Select us-east-1 (or instructor-approved region after checking service availability). Keep the same account, region, team, role and bucket across classes. Assign a unique team ID such as team01. Private spaces alone do not isolate AWS API access; shared-account administrators must enforce per-team resource access or use separate sandbox accounts.

## 00.2 S3 — create persistent storage
Open https://s3.console.aws.amazon.com/s3/home → Buckets → Create bucket. Choose General purpose, globally unique name such as pim-sagemaker-ACCOUNT-workshop (replace ACCOUNT), same region, Bucket owner enforced, all Block Public Access options enabled, SSE-S3 default encryption, versioning optional. Record bucket name. No folders or bucket public policy needed. Notebooks write under pim3-TEAM/. Keep these objects until Day 3 is complete. Reference: https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-bucket-overview.html

## 00.3 IAM — execution roles and caller access
Administrator: https://console.aws.amazon.com/iam/ → Roles → Create role → AWS service → SageMaker. Name PIM-SageMaker-ExecutionRole (or team-specific role). Trust service sagemaker.amazonaws.com with sts:AssumeRole. In a dedicated disposable training account, AmazonSageMakerFullAccess is a convenient broad starting policy, not a least-privilege production policy. Review and narrow to course resources; do not grant AdministratorAccess to students. Add bucket-specific access and role-specific PassRole where not already allowed. The Studio profile execution role calls APIs; the job/pipeline execution role reads/writes S3 and runs jobs. They may be the same role in a dedicated sandbox. The human login identity also needs authorized Studio access, not permission to edit IAM policies. Use custom Studio setup with existing approved roles. For a shared account use administrator-designed policies and boundaries per team; simply adding a narrow Allow to a broad Allow does not restrict existing rights.

Example supplementary policy (replace ACCOUNT, BUCKET, TEAM, ROLE_NAME; attach only to approved Studio/job roles as appropriate). This is NOT a complete standalone permissions policy or a restriction on broader permissions:
```json
{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":["s3:GetBucketLocation","s3:ListBucket"],"Resource":"arn:aws:s3:::BUCKET"},{"Effect":"Allow","Action":["s3:GetObject","s3:PutObject","s3:AbortMultipartUpload"],"Resource":"arn:aws:s3:::BUCKET/pim3-TEAM/*"},{"Effect":"Allow","Action":"iam:PassRole","Resource":"arn:aws:iam::ACCOUNT:role/ROLE_NAME","Condition":{"StringEquals":{"iam:PassedToService":"sagemaker.amazonaws.com"}}}]}
```
Verify ECR image pull, CloudWatch log write/read and metrics, SageMaker create/describe/list/stop/delete job, model, endpoint, pipeline, model package permissions as needed. SDK-managed repack and registry steps may require extra permissions. Record role ARN. Reference: https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles.html and https://docs.aws.amazon.com/sagemaker/latest/dg/build-and-manage-access.html

## 00.4 Quotas and budget (administrator)
Open https://console.aws.amazon.com/servicequotas/ → AWS services → Amazon SageMaker AI. Check applied quotas in selected region for JupyterLab space instance, ml.m5.large training, processing, endpoint and transform, concurrent training jobs and tuning jobs. Multiply by number of simultaneously active teams and allow additional pipeline repack jobs. Request increases before class if necessary; approval is not guaranteed. Test chosen instance/container availability. Open Billing and Cost Management → Budgets → Create budget → cost budget; set approved USD threshold and email alerts. Budgets are alerts, not hard spending caps. Check cost allocation and remove unnecessary endpoints. Reference: https://docs.aws.amazon.com/sagemaker/latest/dg/regions-quotas.html

## 00.5 Studio domain, network and profile (administrator)
Open Amazon SageMaker AI console (not SageMaker Unified Studio) → Domains → Create domain. Use custom setup for shared accounts; select approved IAM or IAM Identity Center authentication, existing execution role, VPC and subnets per organization policy. For a dedicated sandbox, approved public internet access mode simplifies package downloads; this does not require public S3 or a public notebook. For VPC-only mode ensure DNS, routing, NAT or necessary VPC endpoints and an approved Python package mirror. No manually created EC2 is needed. Wait until domain is InService. Create user profiles with authorized execution roles, assign access to each student/team. Launch Studio using assigned profile. References: https://docs.aws.amazon.com/sagemaker/latest/dg/onboard-custom.html and https://docs.aws.amazon.com/sagemaker/latest/dg/domain-user-profile-add.html

## 00.6 JupyterLab (student)
Studio → JupyterLab → Create space (or open assigned space). Use private space pim-mlops-team01, small supported CPU instance, SageMaker Distribution image with Python 3.13 (compatibility trial) available, 10–20 GB suggested storage. Run space and open JupyterLab. Upload the matching daily ZIP and PIM_Start_Here_Project_v22.ipynb into the same parent directory, set DAY and run the extraction cell. Open Day_x_MLOps.ipynb and run Step 01 to inspect the existing compatible kernel; install dependencies only at their point of use. Edit the first notebook configuration cell with bucket, region, role ARN, unique team and approved job instance; save the notebook and enter the same settings each day. Continue to the next step; never put keys in notebooks. Stop (not delete) the space after daily cleanup.

## 00.7 ECR, CloudWatch and other services
Do not create ECR repositories: labs use AWS-provided sklearn 1.4-2 images. Jobs create/use CloudWatch logs automatically; no custom dashboard required. Verify access to CloudWatch Logs and Metrics. Notebooks create Training Jobs, Processing Jobs, Model Registry, Pipelines, endpoint configurations, endpoints and optional tuning/batch jobs. Do not create these manually. No Lambda, API Gateway, CodePipeline, separate database or standalone EC2 is needed for the core labs.

## 00.8 Managed MLflow (instructor, before Day 1)
Use the managed **MLflow Tracking Server** resource, not a different MLflow App resource, because Lab 10 uses a tracking-server ARN. In Studio → MLflow → create tracking server (if offered in region/account). Use a unique name, same region, Small size if appropriate, compatible server version (3.0.x for the included mlflow==3.0.0 pin), S3 artifact URI s3://BUCKET/mlflow-artifacts/, and an approved server execution role trusted by SageMaker. Grant this role bucket list/location and artifact read/write/delete as required, scoped to the artifact prefix. Grant the Studio role relevant sagemaker-mlflow API actions on the tracking server ARN; in an isolated training account an administrator can use sagemaker-mlflow:* scoped to that ARN for the lab, then narrow for production. UI access also needs sagemaker:CreatePresignedMlflowTrackingServerUrl. Automatic SageMaker registry synchronization is not required. If tracking server/version unavailable, instructor must validate an alternative and adapt Lab 10–12 before class; do not assume a newer MLflow App ARN is interchangeable. Wait until server is available, record ARN, update the first notebook configuration cell and rerun it and run the Day 1 MLflow connection dependency checkpoint to install the MLflow packages using requirements.txt as constraints only if needed. Shared servers require team access controls; separate experiment names are not a security boundary. Stop/delete dedicated server after class according to cost policy. References: https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-create-tracking-server.html ; https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-create-tracking-server-iam.html ; https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-track-experiments.html

## 00.9 Readiness and cleanup
Before class: run Steps 01 and 02 of Day 1, then dry-run actual training, endpoint, pipeline and MLflow in instructor account. A successful STS or S3 check does not prove all permissions or quota availability. Daily: run the daily cleanup section, verify endpoints deleted and jobs stopped/completed, preserve state and S3 artifacts, stop JupyterLab. Final: instructor reviews all teams' resources, stops/deletes dedicated MLflow server, removes unneeded S3 objects (including versions if enabled), logs, spaces and domain only after confirming retention requirements. Do not delete shared infrastructure. No live AWS validation has been performed on this package.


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

One requirements.txt lists all workshop dependencies. Normal notebook checkpoints use it as constraints (-c) and install only the requested libraries. The recovery command -r installs the complete set only if needed.


## V23 compatibility note
V23 PyArrow hotfix: install pyarrow==20.0.0 before SDK/MLflow imports. After changing packages restart the kernel and rerun initialization cells; do not repeat paid jobs. This does not resolve SDK v2/v3 or packaging conflicts. Use a dedicated compatible workshop kernel (Python 3.12 fallback) rather than modifying a shared Studio base environment. Python 3.13 remains experimental for SDK v2.
