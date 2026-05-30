# Project 5: Boto3 Infrastructure Inventory

## What I built
A Python script that queries an AWS account using Boto3 and generates
a formatted infrastructure inventory report. Currently detects EC2
instances and S3 buckets with details like instance type, state,
availability zone, and creation date. Output saved to inventory.txt.

## What I learned
- Boto3 is the AWS SDK for Python — eliminates the need for the console
  for repetitive tasks. Everything you can do in the console can be
  done programmatically via Boto3
- Boto3 uses credentials stored in ~/.aws/credentials (set by
  aws configure) automatically — no need to hardcode keys in scripts
- A client must be declared first, specifying which AWS service and
  region to talk to
- AWS returns responses as nested JSON dictionaries — you navigate
  them using keys e.g. instance['State']['Name'] to get "running"
- EC2 instances are grouped under 'Reservations' in the response —
  requires two nested loops to reach individual instances
- S3 is global — list_buckets() returns all buckets across all regions
  in one call, no region needed when creating the client

## What tripped me up
- The EC2 response structure was not obvious — had to print the full
  JSON response to understand the nesting before knowing what to
  extract. Key insight: always print the raw response first when
  working with a new API

## Improvements made independently
- Added dynamic AZ extraction from response instead of hardcoding region
- Added f-string column padding for readable formatted output
- Added .gitignore to prevent inventory.txt from being pushed to GitHub

## Screenshots

![Console Output](<Screenshot 2026-05-30 161058.png>)


![Inventory File](<Screenshot 2026-05-30 161447.png>)

## Cert relevance
SAA-C03 - EC2 (describe-instances API), S3 (list-buckets API),
IAM (credential chain, instance profiles)