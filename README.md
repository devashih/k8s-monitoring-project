# Kubernetes Monitoring on AWS EKS

## Architecture
- Flask app containerized with Docker
- Image stored in Amazon ECR
- Deployed on AWS EKS with 2 replicas
- Prometheus + Grafana monitoring via Helm
- AWS CloudWatch Container Insights enabled

## Tech Stack
Docker | Kubernetes | AWS EKS | ECR | Prometheus | Grafana | Helm | CloudWatch

## Files
- `app/` - Flask application + Dockerfile
- `k8s/deployment.yaml` - Kubernetes Deployment
- `k8s/service.yaml` - Kubernetes LoadBalancer Service
