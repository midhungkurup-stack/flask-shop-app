# End-to-End DevSecOps & GitOps Pipeline — Flask Shop App

A production-grade automated **DevSecOps & GitOps CI/CD pipeline** deploying a containerized Python Flask e-commerce application onto a lightweight Kubernetes (**k3s**) cluster on AWS EC2.

## Architecture Workflow

```
Developer (Git Push)
       │
       ▼
GitHub Actions (CI Pipeline)
  ├── 1. SAST Code Quality & Security Scan (SonarQube)
  ├── 2. Docker Image Build & Push (Docker Hub)
  ├── 3. Container Vulnerability Scan (Trivy)
  └── 4. Automated GitOps Manifest Tag Update (k8s/deployment.yaml)
       │
       ▼
Argo CD (GitOps CD Controller)
  └── Detects manifest changes & auto-syncs to k3s Cluster (Zero-Downtime)
```

## Tech Stack
* **Application:** Python 3, Flask, Gunicorn
* **Cloud & OS:** AWS EC2 (Ubuntu Linux)
* **Containerization & Orchestration:** Docker, Kubernetes (k3s)
* **CI/CD & GitOps:** GitHub Actions, Argo CD
* **DevSecOps Security:** SonarQube (SAST), Trivy (Container Image Scanning)

## End-to-End GitOps Verification & Screenshots

### 1. Initial Production State (v1 Live Application)
Baseline deployment running on Kubernetes NodePort `30001`:

<img width="1312" height="816" alt="live-app1" src="https://github.com/user-attachments/assets/c55e71e1-3977-4423-9e57-7518fca419f8" />


### 2. SonarQube Static Code Analysis (SAST)
Automated code quality and security analysis passing all Quality Gate checks (0 Bugs, 0 Vulnerabilities, 0 Code Smells):

<img width="1376" height="768" alt="sonarqube" src="https://github.com/user-attachments/assets/a8c4b718-52f9-4d6c-8634-b687ecd8e2a2" />


### 3. Argo CD GitOps Continuous Delivery
Argo CD automatically detects the updated image tag in `k8s/deployment.yaml` and syncs the cluster state (`Healthy & Synced`):

<img width="1312" height="816" alt="argocd" src="https://github.com/user-attachments/assets/641894b5-dcc5-4405-bea9-257c7f2224be" />


### 4. Automated GitOps Rollout (v2 Live Application)
Zero-downtime deployment reflected automatically on the live application:

<img width="1360" height="784" alt="live-app2" src="https://github.com/user-attachments/assets/7472e379-3574-424e-9a9c-d908ece97db0" />


## Key DevSecOps & GitOps Features Implemented
* **Automated Security Gates:** Every code push triggers SonarQube SAST analysis and Trivy container vulnerability scanning before deployment.
* **Immutable Image Tagging:** Docker images are tagged dynamically using GitHub run numbers (`midhungkurup/flask-shop-app:<run_number>`), ensuring full traceability and instant rollbacks.
* **Declarative GitOps Sync:** Argo CD continuously monitors the `k8s/` directory and enforces the desired cluster state with `Auto-Sync`, `Prune`, and `Self-Heal` enabled.
