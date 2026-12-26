# Lab 1: Local-First MLOps Stack (MLflow + PostgreSQL + MinIO)

Welcome to **Lab 1** of **NextGen Ops with Sajan**. In this lab, we build a modular, local-first MLOps experiment tracking stack using **Docker Compose**:

* **MLflow Tracking Server** — Orchestrates experiments, parameters, metrics, and UI.
* **PostgreSQL** — Backend metadata store (runs, params, metrics, tags).
* **MinIO** — S3-compatible object storage for heavy artifacts (models, plots, CSVs).
* **create-bucket (init container)** — Automatically creates the `mlflow` bucket on startup.

---

## Architecture Diagram

```mermaid
flowchart LR
    A["log_run.py<br/>(Python Script)"] -->|1. Log params, metrics & artifacts| B["MLflow Tracking Server<br/>localhost:5000"]
    U["Browser UI"] -->|View experiments & compare runs| B
    B -->|2. Save metadata<br/>(params, metrics, tags)| C[("PostgreSQL<br/>Port: 5432")]
    B -->|3. Save artifacts<br/>(models, plots, CSVs)| D[("MinIO S3 Storage<br/>API: 9000 | UI: 9001")]
    E["create-bucket<br/>(Init Container)"] -.->|Startup: creates 'mlflow' bucket| D
```

---

## Troubleshooting Note: MinIO Image Pull Fix

During setup, the default `minio/minio` and `minio/mc` images caused pull errors. To keep the local stack stable and reproducible, we switched to:

* `pgsty/minio` (instead of `minio/minio`)
* `pgsty/mc` (instead of `minio/mc`)

Update these image names inside your `docker-compose.yml` before starting the stack.

---

## Prerequisites

* Docker Desktop (running)
* Python 3.9+
* Git

---

## Project Structure

```text
mlops-lab01-mlflow-postgres-minio/
├── .env.example        # Sample environment variables (never commit real .env)
├── .gitignore          # Files ignored by Git
├── docker-compose.yml  # MLflow, Postgres, MinIO & bucket init setup
├── log_run.py          # Sample Python script to log a run & artifact
└── README.md           # Lab documentation
```

---

## Quick Start

### 1. Create your environment file
Copy `.env.example` to `.env` and update the passwords locally:
```bash
cp .env.example .env
```

### 2. Start the stack
```bash
docker compose up -d
```

### 3. Verify services
* **MLflow UI:** `http://localhost:5000`
* **MinIO Console:** `http://localhost:9001`

### 4. Log a test run
```bash
python log_run.py
```

---

## Security Reminder
Never push your real `.env` file, API keys, or passwords to GitHub. Always use `.env.example` with dummy placeholder values.
