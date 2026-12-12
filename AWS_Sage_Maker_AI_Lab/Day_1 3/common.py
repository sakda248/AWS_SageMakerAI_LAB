# Shared setup only: the AWS operations themselves are in each notebook.
from pathlib import Path
import os, json, re, time, io, tarfile
import boto3, sagemaker, pandas as pd
from botocore.exceptions import ClientError
from sagemaker.sklearn.estimator import SKLearn
from sagemaker.sklearn.model import SKLearnModel
from sagemaker.inputs import TrainingInput
root = next(
    (p for p in [Path.cwd(), *Path.cwd().parents] if (p/'config.json').exists()),
    None
)
if root is None: raise RuntimeError('Open the notebook inside the workshop folder')
os.chdir(root)
c = json.loads(Path('config.json').read_text())
region, bucket, role, team, instance = [c[k] for k in [
    'region',
    'bucket',
    'role',
    'team',
    'instance'
]]
assert re.fullmatch(
    r'[a-z0-9][a-z0-9-]{0,15}',
    team
) and not team.endswith('-'), 'Use unique team ID'
assert not bucket.startswith('YOUR_') and role.startswith('arn:'), 'Edit config.json first'
bs = boto3.Session(region_name=region)
sm, s3, runtime = [bs.client(x) for x in ['sagemaker','s3','sagemaker-runtime']]
sess = sagemaker.Session(boto_session=bs, default_bucket=bucket)
name = 'pim3-' + team
base = f's3://{bucket}/{name}'
statefile = Path(f'.state-{team}.json')
state = json.loads(statefile.read_text()) if statefile.exists() else {}
identity = bs.client('sts').get_caller_identity()['Account']
context = [identity, region, bucket, role, team]
if state and state.get('context') != context: raise RuntimeError('State belongs to a different account/region/bucket/role/team')
state['context'] = context

def save(**values):
    state.update(values)
    statefile.write_text(json.dumps(state, indent=2))

def unique(label): return f'{name}-{label}-{time.time_ns()//1000000}'

def est(n=50, session=sess):
    return SKLearn(entry_point='train.py', source_dir='workers', role=role,
        instance_type=instance, instance_count=1, framework_version='1.4-2', py_version='py3',
        sagemaker_session=session, output_path=base+'/models', code_location=base+'/code',
        hyperparameters={'n-estimators':n}, base_job_name=name+'-train', max_run=900,
        metric_definitions=[{
            'Name':k,
            'Regex':k+r'=([0-9.]+)'
        } for k in ['f1','accuracy']])

def inputs(train, val):
    return {'train':TrainingInput(train,content_type='text/csv'),
            'validation':TrainingInput(val,content_type='text/csv')}

def model_for(uri, session=sess, model_name=None):
    return SKLearnModel(model_data=uri, role=role, entry_point='inference.py', source_dir='workers',
        framework_version='1.4-2', py_version='py3', sagemaker_session=session, name=model_name,
        code_location=base+'/serving')

def read_s3(uri):
    b,k=uri[5:].split('/',1); return s3.get_object(Bucket=b,Key=k)['Body'].read()

def artifact_metrics(uri):
    with tarfile.open(fileobj=io.BytesIO(read_s3(uri)),mode='r:gz') as t:
        member=next(m for m in t.getmembers() if m.name.lstrip('./')=='metrics.json')
        return json.load(t.extractfile(member))

def invoke(ep):
    payload=[[25,34.27,3,12],[1,110,7,55]]
    res=runtime.invoke_endpoint(
        EndpointName=ep,
        ContentType='application/json',
        Accept='application/json',
        Body=json.dumps(payload)
    )
    print('Input:',payload,'Prediction:',res['Body'].read().decode())
