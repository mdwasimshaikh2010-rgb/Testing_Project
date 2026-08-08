# Real-Time AI + Cloud + DevOps/MLOps Local Project

Run this production-style AI prediction platform locally with Docker Desktop.

Architecture:
Client -> Nginx -> FastAPI -> ML model
                         -> Redis cache
                         -> PostgreSQL audit
Metrics -> Prometheus -> Grafana

## Start
docker compose up --build

URLs:
API: http://localhost:8080
Swagger: http://localhost:8080/docs
Health: http://localhost:8080/health
Prometheus: http://localhost:9090
Grafana: http://localhost:3000
Grafana login: admin / admin

## Test
PowerShell:
Invoke-RestMethod -Method Post -Uri http://localhost:8080/predict -ContentType "application/json" -Body '{"age":35,"income":75000,"credit_score":720,"tenure":5}'

Linux/macOS:
curl -X POST http://localhost:8080/predict -H "Content-Type: application/json" -d '{"age":35,"income":75000,"credit_score":720,"tenure":5}'

## Train a new model
docker compose --profile training run --rm trainer
docker compose restart api

## Environments
config/dev.env, config/stage.env and config/prod.env are provided.
In real AWS/GCP deployment, isolate environments using separate accounts/projects and CI/CD approvals.

## Cloud mapping
AWS: S3, SageMaker, ECR, EKS/ECS, RDS, ElastiCache, CloudWatch.
GCP: Cloud Storage, Vertex AI, Artifact Registry, Cloud Run/GKE, Cloud SQL, Memorystore, Cloud Monitoring.

Only claim tools and responsibilities you can explain in an interview.
