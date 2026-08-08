# AWS AI Prediction Platform

Interview story:
1. Dev: develop/test FastAPI and model integration.
2. Stage: build Docker image and deploy to Kubernetes/EKS.
3. Production: promote the tested image after approval.
4. S3 stores ML data.
5. SageMaker can host training/inference.
6. ECR stores container images.
7. Terraform manages cloud infrastructure.
8. CloudWatch handles logs and metrics.

Security:
- IAM least privilege.
- Separate accounts/projects or isolated environments.
- Secrets Manager for secrets.
- Private networking where required.
