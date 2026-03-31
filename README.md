#  Cloud Native DevOps Project

<p align="center">
  <b> End-to-End cloud-native DevOps pipeline with CI/CD (GitHub Actions), containerization (Docker), monitoring (Prometheus), and infrastructure setup (Kubernetes, Terraform)</b>
</p>

---

## Badges

<p align="center">

![CI](https://github.com/Swati-Kamble28/cloud-native-devops-project/actions/workflows/ci-cd.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.0.3-black)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Coverage](https://img.shields.io/badge/Coverage-88%25-brightgreen)

</p>

---

##  Overview

This project demonstrates a **real-world, production-style DevOps pipeline** built with modern tools and best practices.

It integrates:

* Backend API development
* Automated CI/CD pipelines
* Containerization
* Security scanning
* Observability (metrics monitoring)
* Infrastructure-ready setup

 Designed to simulate **industry-grade DevOps workflows**.

---

## Architecture

```text
Developer → GitHub → CI/CD (GitHub Actions) → Docker Build → Trivy Scan → Deployment Ready
                                   ↓
                              Prometheus (Metrics)
```

---

## Tech Stack

### Backend

* Flask (REST API)
* Gunicorn (Production server)

###  DevOps

* GitHub Actions (CI/CD)
* Docker (Containerization)
* Trivy (Security scanning)

###  Monitoring

* Prometheus (Metrics collection)

###  Infrastructure (Prepared)

* Kubernetes (k8s manifests)
* Terraform (IaC structure)

---

## Project Structure

```bash
cloud-native-devops-project/
│
├── app/                # Flask backend
├── tests/              # Pytest test suite
├── monitoring/         # Prometheus configs
├── k8s/                # Kubernetes manifests
├── terraform/          # Infrastructure configs
├── .github/workflows/  # CI/CD pipeline
├── Dockerfile
├── requirements.txt
└── README.md
```

---

##  Key Features

 REST API with multiple endpoints
Health & readiness probes
Prometheus metrics (`/metrics`)
Automated testing (Pytest)
Test coverage reporting (~88%)
Docker image build & scan
CI/CD automation (GitHub Actions)
 Security scanning with Trivy

---

## API Endpoints

| Endpoint       | Description        |
| -------------- | ------------------ |
| `/`            | Service status     |
| `/health`      | Health check       |
| `/ready`       | Readiness check    |
| `/api/v1/info` | Project metadata   |
| `/metrics`     | Prometheus metrics |

---

##  Quick Start

### 1️ Clone Repository

```bash
git clone https://github.com/Swati-Kamble28/cloud-native-devops-project.git
cd cloud-native-devops-project
```

### 2 Setup Environment

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # Linux/Mac
```

### 3 Install Dependencies

```bash
pip install -r requirements.txt
```

### 4 Run Application

```bash
python -m app.main
```

 Open: http://localhost:5000

---

## Testing & Coverage

```bash
pytest -v --cov=app --cov-report=term-missing
```

Fully automated in CI
Coverage reports generated

---

##  Docker

### Build Image

```bash
docker build -t cloud-native-devops-project .
```

### Run Container

```bash
docker run -p 5000:5000 cloud-native-devops-project
```

---

##  CI/CD Pipeline

The pipeline performs:

* Dependency installation
* Automated tests execution
* Code coverage analysis
* Docker image build
* Security scan using Trivy
* Image push (on main branch)

---

##  Security

* Integrated **Trivy** vulnerability scanning
* Detects HIGH & CRITICAL vulnerabilities
* Pipeline can enforce security gates

---

##  Monitoring

* Prometheus collects application metrics
* Metrics exposed via:

```bash
http://localhost:5000/metrics
```

 

## Future Enhancements

* Grafana dashboards (visual monitoring)
*  Kubernetes deployment
*  Helm charts
*  Cloud deployment (AWS/GCP/Azure)
*  Logging (ELK stack)




## Author

**Swati Shrimant Kamble**


---

##  Support

If you like this project:

 Star the repo
 Fork it
Use it in your portfolio

---
