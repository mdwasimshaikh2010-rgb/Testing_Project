terraform {
  required_version = ">= 1.6.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 6.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

resource "google_storage_bucket" "documents" {
  name                        = "${var.project_id}-${var.environment}-documents-demo"
  location                    = var.region
  uniform_bucket_level_access = true
}

resource "google_cloud_run_v2_service" "api" {
  name     = "document-ai-${var.environment}"
  location = var.region

  template {
    containers {
      image = var.container_image
      resources {
        limits = {
          cpu    = "1"
          memory = "512Mi"
        }
      }
    }
  }
}

variable "project_id" {
  type = string
}

variable "region" {
  type    = string
  default = "us-central1"
}

variable "environment" {
  type = string
}

variable "container_image" {
  type = string
}
