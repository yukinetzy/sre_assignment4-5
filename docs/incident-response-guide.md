# Incident Response Guide

## Overview

This guide provides structured procedures for detecting, responding to, and resolving incidents affecting the microservices system.

## Incident Classification

### P1 - Critical
- Affects entire system or core functionality
- All users impacted
- Data loss or security breach
- Response time: < 5 minutes

**Examples:**
- All services down
- Database corruption
- Security breach detected
- Revenue-impacting feature unavailable

### P2 - High
- Affects significant functionality
- Majority of users impacted
- Service degradation
- Response time: < 15 minutes

**Examples:**
- Payment service down
- Order processing slow
- Auth service errors

### P3 - Medium
- Limited impact
- Some users affected
- Non-critical functionality
- Response time: < 1 hour

**Examples:**
- Chat service errors
- Product catalog slow
- Intermittent errors

### P4 - Low
- Minimal impact
- Single user or feature affected
- Response time: < 4 hours

**Examples:**
- UI rendering issues
- Non-critical data sync delay

## Incident Response Process

### Phase 1: Detection (0-5 minutes)

#### Automated Detection
1. Prometheus alerts trigger
2. Alert routed to on-call
3. Slack/PagerDuty notification sent

#### Manual Detection
1. User reports issue
2. Support team escalates
3. On-call engineer notified

#### Detection Triggers
```
- Service health check failure
- Error rate > 5%
- Latency > 1 second (p95)
- Availability < 95%
- CPU > 90% for 5 minutes
- Memory > 95%
- Database connection pool exhaustion
```

### Phase 2: Triage (5-15 minutes)

#### Initial Assessment
1. **Severity:** Classify using priority matrix
2. **Scope:** Determine affected services/users
3. **Business Impact:** Calculate revenue/user impact
4. **Communication:** Notify stakeholders

#### Triage Checklist
- [ ] Service confirmed down
- [ ] Severity determined
- [ ] Incident commander assigned
- [ ] Responders assembled
- [ ] War room opened
- [ ] Incident ticket created
- [ ] Customer communication planned

### Phase 3: Investigation (15-60 minutes)

#### Information Gathering
```bash
# Check service status
docker-compose ps
kubectl get pods -n sre-microservices

# View recent logs
docker logs <service-name>
kubectl logs -n sre-microservices <pod-name>

# Check metrics
# Visit http://localhost:9090/alerts (Prometheus)
# Check Grafana dashboards
```

#### Common Issues and Diagnostics

**Issue: Service container crashed**
```bash
# Check container logs
docker inspect <container-id>
docker logs <container-id> --tail 100

# Restart service
docker-compose restart <service-name>
```

**Issue: Database connection failure**
```bash
# Verify database is running
docker-compose ps postgres
# Check connectivity
docker exec <service-container> curl http://postgres:5432

# View database logs
docker logs postgres
```

**Issue: High memory usage**
```bash
# Check memory stats
docker stats

# Identify memory leak
# Kill container to trigger restart policy
docker kill <container-id>
```

**Issue: High CPU usage**
```bash
# Check CPU usage
docker stats

# Check running processes
docker exec <container-id> top

# Look for infinite loops or inefficient queries
```

**Issue: Network connectivity**
```bash
# Check service connectivity
docker exec <container-id> ping postgres
docker exec <container-id> curl http://other-service:8000/health

# Check DNS resolution
docker exec <container-id> nslookup service-name
```

#### Root Cause Analysis

1. **Correlate events:**
   - Check timestamps of alerts
   - Compare with deployments/changes
   - Look for pattern in metrics

2. **Review recent changes:**
   - Check git log
   - Verify recent deployments
   - Review configuration changes

3. **Check resource constraints:**
   - Disk space: `df -h`
   - Memory: `free -h`
   - CPU: `top`
   - Network: `netstat -an`

### Phase 4: Remediation (varies)

#### Immediate Actions (< 5 minutes)

1. **Restart affected service:**
   ```bash
   docker-compose restart <service-name>
   # OR
   kubectl rollout restart deployment/<name> -n sre-microservices
   ```

2. **Kill stuck processes:**
   ```bash
   docker kill <container-id>
   # Auto-restart via health checks
   ```

3. **Scale service:**
   ```bash
   docker-compose scale <service-name>=3
   # OR
   kubectl scale deployment/<name> --replicas=3 -n sre-microservices
   ```

#### Short-term Actions (5-30 minutes)

1. **Apply configuration fix:**
   - Update environment variables
   - Fix .env file
   - Restart service

2. **Deploy hotfix:**
   ```bash
   docker-compose up --build <service-name> -d
   ```

3. **Database recovery:**
   ```bash
   # If corruption detected
   docker-compose down postgres
   # Restore from backup if available
   docker-compose up postgres -d
   ```

#### Long-term Actions (>30 minutes)

1. Full deployment of fix
2. Canary deployment strategy
3. Blue-green deployment
4. Feature rollback if needed

### Phase 5: Communication

#### Immediate (During incident)
- Update incident ticket every 10 minutes
- Slack status updates
- Customer notification (if needed)

**Template:**
```
[12:30 UTC] INCIDENT: Order Service intermittent errors
Status: INVESTIGATING
Affected: Order creation/updates
Impact: Some users seeing "Processing" errors
Next update: 12:40 UTC
```

#### During Resolution
```
[12:45 UTC] Root cause found: Database connection pool exhausted
Status: REMEDIATING
Action: Restarting order-service
Expected resolution: 12:50 UTC
```

#### Post-Resolution
```
[12:50 UTC] RESOLVED: Service recovered
Status: MONITORING
All services operational
No data loss reported
Monitoring for recurrence
```

### Phase 6: Postmortem (within 24 hours)

#### Postmortem Template

```markdown
# Incident Postmortem

## Executive Summary
[2-3 sentence summary of what happened and impact]

## Timeline
- 12:30 UTC: Alerts triggered for high error rate
- 12:35 UTC: Team assembled, database connection pool identified
- 12:40 UTC: Determined pool exhaustion due to unclosed connections
- 12:45 UTC: Restart service and connections refreshed
- 12:50 UTC: Service recovered to normal

## Root Cause
[Detailed analysis of why it happened]

## Impact
- Duration: 20 minutes
- Users affected: ~5%
- Transactions lost: 0
- Revenue impact: ~$500

## Action Items
1. [FIX] Implement connection pooling timeout - Owner: DB Team
2. [PREVENT] Add connection pool monitoring - Owner: Monitoring Team
3. [IMPROVE] Increase connection pool size - Owner: DevOps
4. [IMPROVE] Add circuit breaker pattern - Owner: Engineering

## Preventative Measures
[Describe measures to prevent recurrence]

## Detection Improvements
[Describe earlier detection methods]
```

## Prevention Strategies

### 1. Monitoring Improvements
- Add proactive health checks
- Implement circuit breakers
- Add rate limiting
- Monitor database connection pools

### 2. Infrastructure Resilience
- Service replication
- Failover mechanisms
- Load balancing
- Resource limits and quotas

### 3. Code Quality
- Unit tests
- Integration tests
- Chaos engineering
- Load testing

### 4. Documentation
- Keep runbooks updated
- Document known issues
- Maintain playbooks
- Version control everything

## On-Call Escalation Path

```
Level 1: Junior Engineer (0-2 years)
  ↓ If unresolved after 15 min
Level 2: Senior Engineer (2-5 years)
  ↓ If unresolved after 30 min
Level 3: Tech Lead
  ↓ If unresolved after 1 hour
Level 4: Engineering Manager
  ↓ If unresolved after 2 hours
Level 5: Director/VP
```

## Tools and Access

### Required Access
- SSH to servers
- Docker CLI access
- Kubernetes cluster access
- Database access
- Log aggregation system
- Monitoring dashboards

### Key Commands

```bash
# Service management
docker-compose up/down/restart
kubectl get pods/deployments/services
kubectl logs <pod>
kubectl describe <resource>

# Monitoring
curl http://localhost:9090/alerts
curl http://service:8000/health
curl http://service:8000/metrics

# Debugging
docker exec -it <container> /bin/sh
kubectl exec -it <pod> -- /bin/sh

# Resource inspection
docker inspect <container>
kubectl describe pod <pod>
```

## Related Documents

- [SLI/SLO Document](./SLI-SLO.md)
- [Capacity Planning Report](./capacity-planning-report.md)
- [Monitoring Setup](../monitoring/)
- [Kubernetes Deployment](../k8s/)
