Sec Order Platform
A cloud-native, security-focused Order Management Platform built with FastAPI, PostgreSQL, Kubernetes (kind), and Terraform. This project demonstrates end-to-end DevSecOps practices including containerization, Kubernetes RBAC, zero-trust network policies, metrics collection with Prometheus, and automated security alerting.

Key Features
RESTful Order API: Built with FastAPI with structured data models, authentication, and PostgreSQL persistence.

Containerized Workload: Production-ready Docker image definition (app/Dockerfile) for consistent local and cluster deployments.

Kubernetes Security Hardening:

Dedicated namespace and least-privilege RBAC (k8s/01-namespace-rbac-secret.yaml).

Pod-level traffic isolation using NetworkPolicies (k8s/03-networkpolicy.yaml).

Secrets excluded from version control via .gitignore.

Observability and Alerting:

Prometheus ServiceMonitor for automated metrics scraping (k8s/04-servicemonitor.yaml).

Security alerting rules (k8s/05-security-alert.yaml).

Infrastructure as Code (IaC): Monitoring stack configuration managed via Terraform (terraform/).

Repository Structure
sec-order-platform/

app/

Dockerfile (Container image definition for FastAPI)

auth.py (Authentication and authorization logic)

database.py (Database connection and session management)

main.py (FastAPI application entry point and routes)

models.py (SQLAlchemy / data models)

requirements.txt (Python dependencies)

k8s/

kind-config.yaml (Local Kubernetes cluster config)

00-postgres.yaml (PostgreSQL deployment and service)

01-namespace-rbac-secret.yaml (Namespace, RBAC roles/bindings and Secret template)

02-deployment-service.yaml (FastAPI app deployment and Kubernetes service)

03-networkpolicy.yaml (Zero-trust NetworkPolicy rules)

04-servicemonitor.yaml (Prometheus ServiceMonitor manifest)

05-security-alert.yaml (PrometheusRule for security alerts)

terraform/

providers.tf (Terraform provider configuration)

monitoring.tf (Monitoring stack managed as code)

.terraform.lock.hcl (Locked provider versions)

.gitignore (Excludes secrets, .env, and Terraform state)

Tech Stack
Backend: Python 3.10+, FastAPI, PostgreSQL

Containerization: Docker

Orchestration: Kubernetes (kind)

Security: RBAC, Kubernetes NetworkPolicy, Secret Management

IaC: Terraform

Observability: Prometheus (ServiceMonitor and Alerting Rules)

Prerequisites
Ensure the following tools are installed on your machine:

Docker

kubectl

kind

Terraform

Python 3.10+ (for local development)

Getting Started
Clone the Repository
git clone https://github.com/Cloudy-Mind-Set/sec-order-platform.git
cd sec-order-platform

Run Locally (Development)
cd app
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload

Build the Docker Image
docker build -t sec-order-platform:latest ./app

Deploy to Local Kubernetes (kind)
kind create cluster --config k8s/kind-config.yaml
kind load docker-image sec-order-platform:latest
kubectl apply -f k8s/01-namespace-rbac-secret.yaml
kubectl apply -f k8s/00-postgres.yaml
kubectl apply -f k8s/02-deployment-service.yaml
kubectl apply -f k8s/03-networkpolicy.yaml
kubectl apply -f k8s/04-servicemonitor.yaml
kubectl apply -f k8s/05-security-alert.yaml

Provision Monitoring with Terraform
cd terraform
terraform init
terraform plan
terraform apply

Security Notes
Sensitive files (such as .env, local database secret manifests, and terraform.tfstate) are intentionally excluded via .gitignore.

Before deploying to production, configure real secrets securely (e.g., via Kubernetes Secrets injected by CI/CD or an external secrets manager) and review the RBAC and NetworkPolicy definitions in k8s/.

Author
Susheel Prajapati (@Cloudy-Mind-Set)


sec-order-platform/
├── app/
│   ├── Dockerfile                    # Container image definition for FastAPI
│   ├── auth.py                       # Authentication & authorization logic
│   ├── database.py                   # Database connection & session management
│   ├── main.py                       # FastAPI application entry point & routes
│   ├── models.py                     # SQLAlchemy / data models
│   └── requirements.txt              # Python dependencies
├── k8s/
│   ├── kind-config.yaml              # Local Kubernetes cluster config (kind)
│   ├── 00-postgres.yaml              # PostgreSQL deployment & service
│   ├── 01-namespace-rbac-secret.yaml # Namespace, RBAC roles/bindings & Secret template
│   ├── 02-deployment-service.yaml    # FastAPI app deployment & Kubernetes service
│   ├── 03-networkpolicy.yaml         # Zero-trust NetworkPolicy rules
│   ├── 04-servicemonitor.yaml        # Prometheus ServiceMonitor manifest
│   └── 05-security-alert.yaml        # PrometheusRule for security alerts
├── terraform/
│   ├── providers.tf                  # Terraform provider configuration
│   ├── monitoring.tf                 # Monitoring stack managed as code
│   └── .terraform.lock.hcl           # Locked provider versions
├── .gitignore                        # Excludes secrets, .env, and Terraform state
└── README.md                         # Project documentation

