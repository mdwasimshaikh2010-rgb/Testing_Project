# GCP AI Document Processing

Interview story:
1. Dev: develop and test FastAPI application.
2. Stage: build Docker image, push to Artifact Registry, deploy to Cloud Run.
3. Production: promote the tested image using approval.
4. Cloud Storage stores documents.
5. Vertex AI can be integrated for production model inference.
6. Terraform manages infrastructure.
7. Cloud Logging/Monitoring provides observability.

Security:
- Use dedicated service accounts.
- Apply least-privilege IAM.
- Keep secrets out of Git.
- Use separate GCP projects or isolated resources for environments.
