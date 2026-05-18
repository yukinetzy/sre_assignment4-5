# 🚀 Quick Start Guide

## One-Minute Setup

```bash
# 1. Navigate to project
cd c:\SRE\sre_assignment4-5

# 2. Start the system
docker-compose up --build -d

# 3. Wait 30 seconds for services to start

# 4. Open in browser
# Frontend: http://localhost
# Prometheus: http://localhost:9090
# Grafana: http://localhost:3000 (admin/admin)
```

## What's Running?

```
✅ 6 Microservices
  - Auth Service (http://localhost:8001/health)
  - Product Service (http://localhost:8002/health)
  - User Service (http://localhost:8003/health)
  - Order Service (http://localhost:8004/health)
  - Chat Service (http://localhost:8005/health)
  - Payment Service (http://localhost:8006/health)

✅ Frontend
  - Nginx + HTML (http://localhost)

✅ Database
  - PostgreSQL (localhost:5432)

✅ Monitoring
  - Prometheus (http://localhost:9090)
  - Grafana (http://localhost:3000)

✅ Networking
  - All services connected via Nginx (API Gateway)
```

## Common Tasks

### View Logs
```bash
docker-compose logs -f order-service
docker-compose logs auth-service
```

### Check Service Health
```bash
curl http://localhost:8001/health  # Auth
curl http://localhost:8004/health  # Order
```

### Restart a Service
```bash
docker-compose restart order-service
```

### Scale a Service
```bash
docker-compose up -d --scale order-service=3
```

### Check Metrics
```bash
curl http://localhost:8004/metrics  # Order Service metrics
```

### Access Prometheus UI
```
http://localhost:9090
- Status → Targets (see all monitored services)
- Alerts → (see active alerts)
- Graph → (query metrics)
```

### Access Grafana UI
```
http://localhost:3000
User: admin
Pass: admin

- Add Prometheus datasource: http://prometheus:9090
- Create dashboards with metrics
```

## Simulate an Incident

### Make Order Service Fail
```bash
# Edit .env file and change DATABASE_URL to invalid
# Edit: docker-compose.yml or .env
# Change: postgresql://postgres@postgres/... 
# To: postgresql://invalid:password@nonexistent:5432/db

# Restart service
docker-compose restart order-service

# Watch Grafana dashboard - error rate spikes to 95%
# After ~30 seconds, fix the URL and restart again
```

### Fix and Verify
```bash
# Restore correct DATABASE_URL
# Restart
docker-compose restart order-service

# Check Grafana - metrics normalize
# Check Prometheus - error rate drops to 0%
```

## Run Load Test

```bash
# Run load simulation
python load_simulation.py

# Watch in Grafana for:
# - CPU usage increases
# - Request rate spikes
# - Latency increases
# - Error rate (should stay low)
```

## Database Operations

```bash
# Connect to database
docker-compose exec postgres psql -U postgres

# View databases
\l

# Connect to app database
\c microservices_db

# View tables
\dt

# Exit
\q
```

## Monitoring Checklist

- [ ] All services show green in Prometheus targets
- [ ] No critical alerts in Prometheus
- [ ] Grafana dashboard shows metrics
- [ ] CPU < 80% on all services
- [ ] Memory < 85% on all services
- [ ] Error rate < 1%
- [ ] Response time p95 < 200ms

## Stop the System

```bash
# Stop all services (keep volumes)
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

## Next Steps

1. **Read the documentation:**
   - [COMPREHENSIVE-PROJECT-REPORT.md](./docs/COMPREHENSIVE-PROJECT-REPORT.md)
   - [SLI-SLO.md](./docs/SLI-SLO.md)

2. **Try Kubernetes:**
   - See [KUBERNETES-DEPLOYMENT-GUIDE.md](./docs/KUBERNETES-DEPLOYMENT-GUIDE.md)

3. **Use Terraform:**
   - See [terraform/README.md](./terraform/README.md)

4. **Explore Ansible:**
   - See [ansible/README.md](./ansible/README.md)

5. **Simulate more incidents:**
   - See [incident-response-guide.md](./docs/incident-response-guide.md)

## Helpful URLs

| Component | URL | Username | Password |
|-----------|-----|----------|----------|
| Frontend | http://localhost | - | - |
| API Gateway | http://localhost/api/ | - | - |
| Prometheus | http://localhost:9090 | - | - |
| Grafana | http://localhost:3000 | admin | admin |
| PostgreSQL | localhost:5432 | postgres | postgres |

## Commands Cheat Sheet

```bash
# Docker Compose
docker-compose up --build -d           # Start
docker-compose down                    # Stop
docker-compose ps                      # Status
docker-compose logs -f <service>       # Logs
docker-compose restart <service>       # Restart
docker-compose scale <service>=3       # Scale

# Docker
docker ps                              # Running containers
docker logs <container-id>             # View logs
docker exec -it <id> /bin/sh           # Shell access
docker stats                           # Resource usage

# Curl (Testing)
curl http://localhost:8001/health      # Health check
curl http://localhost:8004/metrics     # Metrics
curl -X POST http://localhost:8004/orders -d '...'  # Create order
```

## Troubleshooting

### Services not starting
```bash
docker-compose up --build -d
docker-compose logs
# Check for errors
```

### Can't connect to database
```bash
# Test connection
docker-compose exec order-service curl http://postgres:5432

# Check logs
docker-compose logs postgres
```

### No data in Prometheus
```bash
# Check targets
curl http://localhost:9090/api/v1/targets

# Check if services are exposing metrics
curl http://localhost:8001/metrics
```

### High resource usage
```bash
# Check which services are using resources
docker stats

# Restart if needed
docker-compose restart <service-name>
```

## Need Help?

- Check logs: `docker-compose logs <service>`
- Read docs: `docs/` folder
- Check Grafana dashboard
- View Prometheus alerts: http://localhost:9090/alerts

---

**Happy monitoring! 🎉**
