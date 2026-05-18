# End-to-End SRE Implementation: Comprehensive Microservices Architecture

## 🎯 Project Overview

This is a **complete Site Reliability Engineering (SRE) implementation** for a distributed microservices system. It demonstrates all core SRE practices including multi-orchestration, infrastructure automation, monitoring, incident response, and capacity planning.

### ✨ Key Features

- **6+ Microservices:** auth-service, product-service, user-service, order-service, chat-service, payment-service
- **Frontend:** Nginx + HTML/CSS
- **Multi-Orchestration:** Docker Swarm + Kubernetes
- **Infrastructure as Code:** Terraform for AWS provisioning
- **Automation:** Ansible playbooks for setup and deployment
- **Monitoring:** Prometheus + Grafana with alerting
- **SLI/SLOs:** Defined service levels (99% availability, < 200ms latency, < 1% error rate)
- **Incident Response:** Structured procedures, postmortem analysis
- **Capacity Planning:** Load analysis, scaling strategies, growth projections
- **Documentation:** Comprehensive guides, runbooks, reports

## 📋 Technology Stack

### Containerization
- **Docker** for service containerization
- **Docker Compose** for local development
- **Docker Swarm** for simple clustering

### Orchestration
- **Kubernetes** for production-grade orchestration
- **Helm-ready** manifests for easy customization

### Infrastructure & Automation
- **Terraform** for AWS infrastructure provisioning
- **Ansible** for configuration management and deployment automation

### Monitoring & Observability
- **Prometheus** for metrics collection and alerting
- **Grafana** for visualization and dashboards

### Backend Services
- **Python + FastAPI** for all microservices
- **PostgreSQL** for data persistence

## 📁 Project Structure

```
sre_assignment4-5/
├── services/                  # 6 microservices
│   ├── auth-service/
│   ├── product-service/
│   ├── user-service/
│   ├── order-service/
│   ├── chat-service/
│   └── payment-service/
├── frontend/                  # Web UI
│   └── index.html
├── k8s/                       # Kubernetes manifests (11 files)
│   ├── 01-namespace-and-configmaps.yml
│   ├── 02-postgres.yml
│   ├── 03-11-service-deployments.yml
│   └── ...
├── ansible/                   # Ansible playbooks
│   ├── 01-setup-dependencies.yml
│   ├── 02-setup-docker-swarm.yml
│   ├── 03-04-kubernetes-setup.yml
│   ├── 05-06-deployment-playbooks.yml
│   ├── 07-setup-monitoring.yml
│   └── inventory.ini
├── terraform/                 # Infrastructure as Code
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── terraform.tfvars
├── monitoring/                # Prometheus & Alert configs
│   ├── prometheus.yml
│   └── alert_rules.yml
├── nginx/                     # Nginx configuration
│   └── default.conf
├── docs/                      # Comprehensive documentation
│   ├── COMPREHENSIVE-PROJECT-REPORT.md
│   ├── SLI-SLO.md
│   ├── incident-response-guide.md
│   ├── incident-postmortem-example.md
│   └── capacity-planning-report.md
├── docker-compose.yml         # Local deployment (Docker Compose)
├── load_simulation.py         # Load testing script
└── README.md
```

## 🚀 Quick Start

```bash
cd c:\SRE\sre_assignment4-5
docker-compose up --build -d
```

**Access the system:**
- 🖥️ Frontend: http://localhost
- 📊 Prometheus: http://localhost:9090
- 📈 Grafana: http://localhost:3000 (admin/admin)
- 📝 API Gateway: http://localhost/api/

**Services:**
- Auth Service: http://localhost:8001/health
- Product Service: http://localhost:8002/health
- U🐳 Docker Swarm Deployment

```bash
# Initialize Swarm
docker swarm init

# Deploy stack
docker stack deploy -c docker-compose.yml sre-app

# View services
docker service ls

# Scale services
docker service scale sre-app_order-service=4
```

## ☸️ Kubernetes Deployment

```bash
# Deploy to Kubernetes
kubectl apply -f k8s/01-namespace-and-configmaps.yml
kubectl apply -f k8s/02-postgres.yml
kubectl apply -f k8s/03-auth-service.yml
# ... apply remaining manifests

# Check deployment status
kubectl get deployments -n sre-microservices
kubectl get pods -n sre-microservices

# Access services
kubectl port-forward svc/nginx 8080:80 -n sre-microservices
```

## 🔧 Terraform Infrastructure Provisioning

```bash
cd terraform
terraform init
terraform plan
terraform apply
terraform output public_ip
```

## Ansible Automation

```bash
# Setup dependencies
ansible-playbook -i ansible/inventory.ini ansible/01-setup-dependencies.yml

# Deploy Docker Swarm
ansible-playbook -i ansible/inventory.ini ansible/02-setup-docker-swarm.yml

# Deploy Kubernetes
ansible-playbook -i ansible/inventory.ini ansible/03-setup-kubernetes-prereq.yml
ansible-playbook -i ansible/inventory.ini ansible/04-setup-kubernetes-cluster.yml
ansible-playbook -i ansible/inventory.ini ansible/06-deploy-kubernetes.yml

# Setup monitoring
ansible-playbook -i ansible/inventory.ini ansible/07-setup-monitoring.yml
```

See [Ansible README](./ansible/README.md) for detailed instructions.

## 📊 Monitoring & Observability

### Prometheus Alerts
```
- HighCPUUsage (> 80% for 2 minutes)
- ServiceDown (unreachable for 1 minute)
- HighErrorRate (> 10% for 2 minutes)
- PodCrashLooping (restarts detected)
```

### Grafana Dashboards
- System Overview (CPU, Memory, Disk, Network)
- Service Health (Uptime, Error Rates, Latency)
- Database Performance (Connections, Queries)
- Traffic Analysis (RPS, Error Rates, Latency Percentiles)

### View Metrics
```bash
# Prometheus
curl http://localhost:9090/api/v1/targets

# Service metrics
curl http://localhost:8001/metrics  # auth-service
curl http://localhost:8004/metrics  # order-service
```

## 📋 SLIs and SLOs

**Service Level Indicators (SLIs):**
- Availability: 99%
- Latency (p95): ≤ 200ms
- Error Rate: ≤ 1%
- Throughput: 100-500 RPS

**Service Level Objectives (SLOs):**
- 99% availability per month (7.2 hours downtime budget)
- p95 latency ≤ 200ms
- Error rate ≤ 1%

See [SLI/SLO Document](./docs/SLI-SLO.md) for details.

## 🚨 Incident Management

### Simulate Incident
```bash
# Change DATABASE_URL to invalid
# Edit .env:
DATABASE_URL=postgresql://invalid:password@nonexistent:5432/db

# Restart order-service
docker-compose restart order-service

# Watch Grafana for error spike
# Error rate will spike to ~95%
# Fix by reverting DATABASE_URL and restarting
```

### Response Procedure
1. **Detection** (0-5 min): Alert triggered
2. **Triage** (5-15 min): Severity assessed
3. **Investigation** (15-60 min): Root cause found
4. **Remediation** (varies): Fix applied
5. **Communication:** Status updates sent
6. **Postmortem** (24 hours): Lessons documented

See [Incident Response Guide](./docs/incident-response-guide.md) and [Postmortem Example](./docs/incident-postmortem-example.md).

## 📈 Capacity Planning

### Current Resources
- Total CPU Request: 1.45 cores
- Total Memory Request: 2.56 Gi
- Database Bottleneck: PostgreSQL single instance

### Scaling Recommendations
- **Immediate:** Scale order-service to 3-4 replicas
- **Short-term:** Add Redis cache, database read replicas
- **Long-term:** Multi-region, database sharding

### Load Testing
```bash
python load_simulation.py
python load_simulation.py order
```

See [Capacity Planning Report](./docs/capacity-planning-report.md) for detailed analysis.

## 🧪 Load Simulation

Run load tests:
```bash
# Full system load
python load_simulation.py

# Specific service
python load_simulation.py order

# Monitor in Grafana dashboard
```

Expected findings:
- Order service shows highest CPU usage
- Database becomes bottleneck
- Payment service handles more load due to 3 replicas

## 📚 Documentation

Complete documentation available:

| Document | Purpose |
|----------|---------|
| [COMPREHENSIVE-PROJECT-REPORT.md](./docs/COMPREHENSIVE-PROJECT-REPORT.md) | Full project overview and implementation details |
| [SLI-SLO.md](./docs/SLI-SLO.md) | Service Level Indicators and Objectives definition |
| [incident-response-guide.md](./docs/incident-response-guide.md) | Incident detection, response, and resolution procedures |
| [incident-postmortem-example.md](./docs/incident-postmortem-example.md) | Example postmortem from simulated incident |
| [capacity-planning-report.md](./docs/capacity-planning-report.md) | Load analysis, scaling strategies, growth projections |
| [ansible/README.md](./ansible/README.md) | Ansible playbook documentation |

## 🎓 Learning Outcomes

This project demonstrates:

1. ✅ **Multi-orchestration:** Docker Swarm + Kubernetes deployment strategies
2. ✅ **Infrastructure as Code:** Terraform for reproducible infrastructure
3. ✅ **Configuration Management:** Ansible for automation and consistency
4. ✅ **Observability:** Comprehensive monitoring with Prometheus + Grafana
5. ✅ **SLIs/SLOs:** Defining and measuring service levels
6. ✅ **Incident Management:** Structured response and postmortem analysis
7. ✅ **Capacity Planning:** Growth projection and scaling strategies
8. ✅ **Microservices Architecture:** 6+ independent, scalable services

## 🔍 Troubleshooting

### Services not starting
```bash
# Check logs
docker-compose logs <service-name>

# Rebuild
docker-compose up --build -d

# Kubernetes
kubectl logs -n sre-microservices <pod-name>
```

### Database connection issues
```bash
# Verify database
docker-compose exec postgres psql -U postgres -c "SELECT 1"

# Check connections
docker-compose exec postgres psql -U postgres -c "SELECT count(*) FROM pg_stat_activity"
```

### Monitoring not working
```bash
# Check Prometheus targets
curl http://localhost:9090/api/v1/targets

# Verify Grafana datasource
curl http://localhost:3000/api/datasources
```

### High resource usage
```bash
# Check running containers
docker stats

# Check Kubernetes resources
kubectl top nodes -n sre-microservices
kubectl top pods -n sre-microservices
```

## 📊 System Endpoints Reference

| Component | URL | Port |
|-----------|-----|------|
| Frontend | http://localhost | 80 |
| Nginx (API Gateway) | http://localhost/api/ | 80 |
| Prometheus | http://localhost:9090 | 9090 |
| Grafana | http://localhost:3000 | 3000 |
| Auth Service | http://localhost:8001 | 8001 |
| Product Service | http://localhost:8002 | 8002 |
| User Service | http://localhost:8003 | 8003 |
| Order Service | http://localhost:8004 | 8004 |
| Chat Service | http://localhost:8005 | 8005 |
| Payment Service | http://localhost:8006 | 8006 |
| PostgreSQL | localhost:5432 | 5432 |

## 🛠️ Useful Commands

```bash
# Docker Compose
docker-compose up --build -d          # Start stack
docker-compose down                   # Stop stack
docker-compose logs -f <service>      # View logs
docker-compose restart <service>      # Restart service
docker-compose scale <service>=3      # Scale service

# Kubernetes
kubectl apply -f <manifest>           # Deploy
kubectl get pods -n sre-microservices # List pods
kubectl logs -n sre-microservices <pod>  # View logs
kubectl describe pod <pod> -n sre-microservices  # Details
kubectl exec -it <pod> -- /bin/sh -n sre-microservices  # Shell

# Terraform
terraform init                        # Initialize
terraform plan                        # Review changes
terraform apply                       # Apply changes
terraform destroy                     # Destroy resources

# Ansible
ansible-playbook -i inventory.ini playbook.yml  # Run playbook
ansible-playbook -i inventory.ini playbook.yml --check  # Dry run
```

## ✨ Key Features

### Reliability
- Health checks on all services
- Restart policies for automatic recovery
- Replica sets for redundancy
- Comprehensive alerting

### Scalability
- Horizontal scaling (replicas)
- Vertical scaling (resource limits)
- Load balancing (Nginx)
- Database optimization strategies

### Observability
- Prometheus metrics collection
- Grafana dashboards
- Real-time alerting
- Service dependency mapping

### Automation
- Infrastructure as Code (Terraform)
- Configuration as Code (Ansible)
- Deployment automation
- Health check automation

## 📝 Notes

- Each service has a `/health` endpoint for health checks
- All services use port 8000 internally
- Database connection string in `.env` (configurable)
- Metrics exposed on `/metrics` endpoint (Prometheus format)
- Order Service is critical path (database dependency)
- Payment Service is high-traffic (3 replicas)

## 🎯 Project Completion

All deliverables completed:
- ✅ 6+ microservices deployed
- ✅ Docker Compose orchestration
- ✅ Kubernetes manifests
- ✅ Terraform infrastructure
- ✅ Ansible automation
- ✅ Prometheus + Grafana monitoring
- ✅ SLI/SLO definition
- ✅ Incident response procedures
- ✅ Capacity planning analysis
- ✅ Comprehensive documentation

## Notes
- `order-service` connects to PostgreSQL
- For incident: Change DATABASE_URL and restart
- `outputs.tf` outputs public IP
