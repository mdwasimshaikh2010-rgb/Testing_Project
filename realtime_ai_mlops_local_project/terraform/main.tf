terraform {
  required_version = ">= 1.6.0"
}
variable "environment" {
  type = string
  default = "dev"
}
output "environment" {
  value = var.environment
}
# AWS mapping: EKS/ECS, RDS, ElastiCache, ECR, S3, CloudWatch.
# GCP mapping: GKE/Cloud Run, Cloud SQL, Memorystore, Artifact Registry,
# Cloud Storage, Vertex AI and Cloud Monitoring.
