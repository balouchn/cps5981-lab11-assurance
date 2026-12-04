terraform {
  required_providers {
    google = {
      source = "hashicorp/google"
      version = "6.13.0"
    }
  }
}

provider "google" {
  project = "cps5981-example"
  region  = "us-central1"
}

resource "google_storage_bucket" "student_data" {
  name     = "cps5981-student-data-example"
  location = "US"
}

resource "google_storage_bucket_iam_member" "public" {
  count  = 0
  bucket = google_storage_bucket.student_data.name
  role   = "roles/storage.objectViewer"
  member = "allUsers"
}

resource "google_project_iam_member" "deploy_bucket_writer" {
  project = "cps5981-example"
  role    = "roles/storage.objectCreator"
  member  = "serviceAccount:cps5981-deploy@example.invalid"
}

resource "google_compute_firewall" "ssh" {
  name    = "cps5981-ssh"
  network = "default"

  allow {
    protocol = "tcp"
    ports    = ["22"]
  }

  source_ranges = ["10.0.0.0/8"]
  target_tags   = ["ssh"]
}

resource "google_service_account" "oidc" {
  account_id   = "cps5981-github"
  display_name = "CPS5981 GitHub deployment"
}

resource "google_iam_workload_identity_pool" "github" {
  workload_identity_pool_id = "cps5981-github"
}

resource "google_iam_workload_identity_pool_provider" "github" {
  workload_identity_pool_id          = google_iam_workload_identity_pool.github.workload_identity_pool_id
  workload_identity_pool_provider_id = "cps5981-github"
  attribute_mapping = {
    "google.subject" = "assertion.sub"
  }
  attribute_condition = "attribute.repository == 'balouchn/cps5981-lab11-assurance'"
  oidc {
    issuer_uri = "https://token.actions.githubusercontent.com"
  }
}

