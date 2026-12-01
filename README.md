# DevOps Flask Demo

Minimal, stateless full-stack Flask application built for live DevOps demonstrations:
**Flask → Docker → Amazon ECR → Kubernetes → Amazon EKS** (with GitHub Actions CI/CD).

## Structure

```text
devops-flask-demo/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── templates/
│   └── index.html
├── tests/
│   └── test_app.py
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
└── .github/
    └── workflows/
        └── deploy.yml
```

## 1. Run Locally (Python)

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pytest -v
python app.py
```

Endpoints on `http://localhost:8080`:
- `/` — HTML frontend showing `APP_VERSION`
- `/api/status` — JSON status & version
- `/health` — Health check endpoint (`200 OK`)

## 2. Run Locally (Docker)

```bash
docker build -t devops-flask-demo:v1 .
docker run -d --name flask-demo -p 8080:8080 -e APP_VERSION=v1 devops-flask-demo:v1
docker ps
docker logs flask-demo
```

## 3. Deploy to Amazon EKS

Replace `<AWS_ACCOUNT_ID>` and `<AWS_REGION>` in `k8s/deployment.yaml` (or let GitHub Actions inject the ECR image automatically), then run:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

### Key `kubectl` Commands for Live Demo & Troubleshooting

```bash
kubectl get nodes
kubectl get deployments
kubectl get pods
kubectl get svc
kubectl describe pod <pod-name>
kubectl logs <pod-name>
kubectl logs -f <pod-name>
kubectl get events --sort-by='.lastTimestamp'
kubectl rollout status deployment/flask-app
kubectl rollout history deployment/flask-app
kubectl rollout undo deployment/flask-app
kubectl get pods -w
```

### GitHub Actions Secrets & Variables

- **Secrets:** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`
- **Variables:** `AWS_REGION` (e.g., `us-east-1`), `EKS_CLUSTER_NAME`
