# Kubernetes Deployment Guide

## Prerequisites

- Docker with Kubernetes enabled (or external K8s cluster)
- kubectl installed and configured
- Images built and available (locally or in registry)

## Quick Deploy to Kubernetes

### Step 1: Build Docker Images

```bash
# Build all service images
cd services/auth-service && docker build -t auth-service:latest . && cd ../..
cd services/product-service && docker build -t product-service:latest . && cd ../..
cd services/user-service && docker build -t user-service:latest . && cd ../..
cd services/chat-service && docker build -t chat-service:latest . && cd ../..
cd services/order-service && docker build -t order-service:latest . && cd ../..
cd services/payment-service && docker build -t payment-service:latest . && cd ../..
```

### Step 2: Deploy to Kubernetes

```bash
# Apply all manifests in order
kubectl apply -f k8s/01-namespace-and-configmaps.yml
kubectl apply -f k8s/02-postgres.yml
kubectl apply -f k8s/03-auth-service.yml
kubectl apply -f k8s/04-product-service.yml
kubectl apply -f k8s/05-user-service.yml
kubectl apply -f k8s/06-chat-service.yml
kubectl apply -f k8s/07-payment-service.yml
kubectl apply -f k8s/08-order-service.yml
kubectl apply -f k8s/09-prometheus.yml
kubectl apply -f k8s/10-grafana.yml
kubectl apply -f k8s/11-nginx.yml
```

### Step 3: Verify Deployment

```bash
# Check namespace
kubectl get namespace sre-microservices

# Check deployments
kubectl get deployments -n sre-microservices

# Check pods
kubectl get pods -n sre-microservices

# Wait for all pods to be ready
kubectl wait --for=condition=ready pod --all -n sre-microservices --timeout=300s

# Check services
kubectl get svc -n sre-microservices

# Check persistent volumes
kubectl get pvc -n sre-microservices
```

### Step 4: Access Services

```bash
# Port forward to Nginx
kubectl port-forward svc/nginx 8080:80 -n sre-microservices
# Access: http://localhost:8080

# Port forward to Grafana
kubectl port-forward svc/grafana 3000:3000 -n sre-microservices
# Access: http://localhost:3000

# Port forward to Prometheus
kubectl port-forward svc/prometheus 9090:9090 -n sre-microservices
# Access: http://localhost:9090

# Port forward to individual services
kubectl port-forward svc/auth-service 8001:8000 -n sre-microservices
kubectl port-forward svc/order-service 8004:8000 -n sre-microservices
```

## Detailed Manifest Breakdown

### 01-namespace-and-configmaps.yml
- Creates `sre-microservices` namespace
- Defines Prometheus configuration
- Defines alert rules

### 02-postgres.yml
- PostgreSQL deployment
- Persistent volume claim
- Service for database
- Secret for password

### 03-11-service-deployments.yml
- Auth, Product, User, Chat, Payment, Order services
- Each with:
  - Deployment with replicas
  - Service for networking
  - Health probes
  - Resource limits
  - Environment variables

### 09-prometheus.yml
- Prometheus deployment
- Service account and RBAC
- Persistent volume
- ConfigMap mount

### 10-grafana.yml
- Grafana deployment
- Service with NodePort
- Persistent volume

### 11-nginx.yml
- Nginx deployment
- Service with NodePort
- ConfigMap with routing rules

## Scaling Services

```bash
# Scale individual deployments
kubectl scale deployment auth-service --replicas=3 -n sre-microservices
kubectl scale deployment order-service --replicas=4 -n sre-microservices

# View scaling in action
kubectl rollout status deployment/order-service -n sre-microservices
```

## Monitoring Deployment

```bash
# View deployment events
kubectl describe deployment order-service -n sre-microservices

# View pod logs
kubectl logs -n sre-microservices -l app=order-service

# Follow logs in real-time
kubectl logs -f -n sre-microservices -l app=order-service

# View pod metrics
kubectl top pods -n sre-microservices
```

## Update Deployments

```bash
# Update image for a deployment
kubectl set image deployment/auth-service auth-service=auth-service:v2 -n sre-microservices

# Rollout history
kubectl rollout history deployment/auth-service -n sre-microservices

# Rollback to previous version
kubectl rollout undo deployment/auth-service -n sre-microservices

# Watch rollout progress
kubectl rollout status deployment/auth-service -n sre-microservices -w
```

## Troubleshooting

### Check pod status
```bash
kubectl get pods -n sre-microservices
# STATUS should be Running
# If CrashLoopBackOff or Pending, investigate logs
```

### View pod logs
```bash
kubectl logs <pod-name> -n sre-microservices

# Previous logs (if crashed)
kubectl logs <pod-name> --previous -n sre-microservices

# All pods for a service
kubectl logs -n sre-microservices -l app=order-service
```

### Describe pod (detailed info)
```bash
kubectl describe pod <pod-name> -n sre-microservices
# Shows events and conditions
```

### Check resource usage
```bash
kubectl top nodes
kubectl top pods -n sre-microservices
```

### Check persistent volumes
```bash
kubectl get pvc -n sre-microservices
kubectl describe pvc <pvc-name> -n sre-microservices

# Check volume status
kubectl get pv
```

### Check service connectivity
```bash
# Get service details
kubectl get svc -n sre-microservices

# Test DNS (from inside pod)
kubectl exec <pod-name> -n sre-microservices -- nslookup postgres

# Test connectivity
kubectl exec <pod-name> -n sre-microservices -- curl http://auth-service:8000/health
```

## Configuration Changes

### Update ConfigMap
```bash
# Edit prometheus configuration
kubectl edit configmap prometheus-config -n sre-microservices

# Apply changes (may need pod restart)
kubectl rollout restart deployment/prometheus -n sre-microservices
```

### Update Secret
```bash
# Create new secret
kubectl create secret generic postgres-secret \
  --from-literal=password=newpassword \
  -n sre-microservices --dry-run=client -o yaml | kubectl apply -f -

# Apply to pods
kubectl rollout restart deployment/postgres -n sre-microservices
```

## Cleanup

```bash
# Delete namespace (all resources)
kubectl delete namespace sre-microservices

# Delete specific resource
kubectl delete deployment order-service -n sre-microservices

# Delete all resources but keep namespace
kubectl delete all --all -n sre-microservices
```

## Useful kubectl Commands

```bash
# General
kubectl cluster-info
kubectl get nodes
kubectl get all -n sre-microservices

# Deployments
kubectl get deployments -n sre-microservices
kubectl describe deployment <name> -n sre-microservices

# Pods
kubectl get pods -n sre-microservices -o wide
kubectl exec -it <pod> -- /bin/sh -n sre-microservices

# Services
kubectl get svc -n sre-microservices
kubectl describe svc <name> -n sre-microservices

# Logs
kubectl logs <pod> -n sre-microservices
kubectl logs -f <pod> -n sre-microservices
kubectl logs <pod> -n sre-microservices | tail -100

# Port forward
kubectl port-forward svc/<service> <local-port>:<service-port> -n sre-microservices

# Resource metrics
kubectl top pods -n sre-microservices
kubectl top nodes
```

## Monitoring with Prometheus

After deployment, Prometheus should scrape metrics from all pods automatically:

```bash
# Access Prometheus
kubectl port-forward svc/prometheus 9090:9090 -n sre-microservices

# View targets
# Open http://localhost:9090/targets

# Example queries
rate(http_requests_total[5m])
histogram_quantile(0.95, http_request_duration_seconds_bucket)
container_memory_usage_bytes
```

## Grafana Dashboards

After deployment, configure Grafana:

```bash
# Access Grafana
kubectl port-forward svc/grafana 3000:3000 -n sre-microservices

# Add Prometheus datasource
# URL: http://prometheus:9090 (inside cluster)
# Access: Proxy (inside cluster)

# Import dashboards
# Create custom dashboards with metrics
```

## Production Considerations

- Use a private container registry (ECR, GCR, Docker Hub)
- Implement network policies
- Setup ingress controller for traffic
- Configure persistent volume storage class
- Implement resource quotas per namespace
- Setup RBAC policies
- Configure image pull secrets
- Implement pod security policies
- Setup log aggregation (ELK, Splunk)
- Configure backup strategy
