
# Serverless Snacks Python CDK

## Setup

Create a venv and activate it:

```shell
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```shell
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## Run Tests

```shell
pytest
```

## Useful commands

```shell
cdk ls          // list all stacks in the app
cdk synth       // emits the synthesized CloudFormation template
cdk deploy      // deploy this stack to your default AWS account/region
```
