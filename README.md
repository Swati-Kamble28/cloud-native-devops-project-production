# Cloud-Native DevOps Project

A production-style DevOps portfolio project using **Flask, Docker, GitHub Actions, Kubernetes, Terraform, Prometheus, and Grafana**.

## Features
- Flask REST API with health, readiness, and info endpoints
- Prometheus metrics endpoint with structured JSON logging
- Security headers on all responses (CSP, X-Frame-Options, X-Content-Type-Options)
- Dockerized app with non-root user and health check
- GitHub Actions CI/CD with testing, coverage, Trivy image scanning, and GHCR publish
- Kubernetes manifests with non-root securityContext and resource limits
- Terraform AWS EC2 provisioning with restricted security groups and auto-resolved AMI
- Grafana auto-provisioned datasource, starter dashboard, and Prometheus alert rules

## Repository Structure
```text
cloud-native-devops-project/
├── app/
├── tests/
│   ├── conftest.py
│   └── test_app.py
├── k8s/
├── terraform/
├── monitoring/
│   ├── prometheus.yml
│   ├── alert-rules.yml
│   └── grafana/
├── .github/workflows/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── Makefile
└── README.md
```

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v
python app/main.py
```

Open:
- http://localhost:5000/
- http://localhost:5000/health
- http://localhost:5000/ready
- http://localhost:5000/api/v1/info
- http://localhost:5000/metrics

## Run full local stack
```bash
cp .env.example .env
# Edit .env and set a strong GRAFANA_ADMIN_PASSWORD before continuing
docker compose up -d --build
```

Open:
- App: http://localhost:5000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

Grafana login uses the credentials set in your `.env` file (`GRAFANA_ADMIN_USER` / `GRAFANA_ADMIN_PASSWORD`).

## Makefile targets
```bash
make install   # create venv and install dependencies
make test      # run pytest with coverage
make fmt       # format code with black
make build     # build Docker image
make up        # docker compose up -d --build
make down      # docker compose down
```

## GitHub setup

1. Replace the image in `k8s/deployment.yaml`:

```text
ghcr.io/YOUR_GITHUB_ORG/cloud-native-devops-project:latest
```

1. Push to GitHub — CI/CD runs tests, scans the image with Trivy, and publishes to GHCR automatically:

```bash
git init
git branch -M main
git add .
git commit -m "Initial commit: production-level cloud-native devops project"
git remote add origin https://github.com/YOUR_GITHUB_ORG/cloud-native-devops-project.git
git push -u origin main
```

## Terraform setup

1. Install Terraform and AWS CLI
1. Run `aws configure`
1. Copy and edit tfvars — `allowed_cidr` is required (no default):

```bash
cd terraform
cp terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars — set allowed_cidr to your IP, e.g. 203.0.113.5/32
terraform init
terraform plan
terraform apply
```

The AMI is resolved automatically to the latest Ubuntu 22.04 LTS for your region — no manual lookup needed.

To enable remote state (recommended for teams), uncomment the `backend "s3"` block in `terraform/provider.tf` and create the S3 bucket and DynamoDB lock table first.

## Kubernetes setup

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/ingress.yaml
```

The Ingress uses `devops.local` by default. For local testing add `127.0.0.1 devops.local` to `/etc/hosts`. For production replace it with your actual domain in `k8s/ingress.yaml`.

## Monitoring & Alerts

Prometheus scrapes `/metrics` every 30s and evaluates the rules in `monitoring/alert-rules.yml`:

| Alert | Condition |
| --- | --- |
| HighErrorRate | > 5% of requests returning 5xx for 2m |
| HighLatency | p95 latency > 1s for 2m |
| AppDown | Target unreachable for 1m |

## Resume bullets

- Built a cloud-native DevOps project using Flask, Docker, GitHub Actions, Kubernetes, Terraform, Prometheus, and Grafana.
- Implemented CI/CD for automated testing, coverage reporting, Trivy vulnerability scanning, and image publishing to GitHub Container Registry.
- Provisioned AWS infrastructure with Terraform using restricted security groups, auto-resolved AMIs, and tagged resources.
- Integrated Prometheus metrics, Grafana dashboards, and alert rules for proactive monitoring and observability.
- Applied production security practices: non-root containers, HTTP security headers, structured JSON logging, and secret management via environment variables.

## Notes

- Replace `YOUR_GITHUB_ORG` in `k8s/deployment.yaml` before applying Kubernetes manifests.
- Never commit `.env` — it is git-ignored. Always copy from `.env.example` and set a strong password.
- `allowed_cidr` in `terraform.tfvars` must be set to your IP — it has no default to prevent accidental open access.
