# Service Level Indicators (SLIs) and Service Level Objectives (SLOs)

## Overview

This document defines the SLIs and SLOs for the microservices infrastructure. SLIs are metrics measuring actual service performance, while SLOs are targets representing the desired performance level.

## SLIs Definition

### 1. Availability
**Metric:** Percentage of successful requests that received a valid response

**Measurement:**
```
Availability = (Total Requests - Failed Requests) / Total Requests × 100
```

**Collection Method:**
- Prometheus metric: `http_requests_total{status=~"2..|3.."}` / `http_requests_total`
- Grafana dashboard widget

### 2. Latency
**Metric:** Response time percentiles (p50, p95, p99)

**Measurement:**
```
P95 Latency = 95th percentile of request duration
P99 Latency = 99th percentile of request duration
```

**Collection Method:**
- Prometheus metric: `histogram_quantile(0.95, http_request_duration_seconds_bucket)`
- Monitored per service

### 3. Error Rate
**Metric:** Percentage of requests resulting in 5xx errors

**Measurement:**
```
Error Rate = (5xx Errors) / Total Requests × 100
```

**Collection Method:**
- Prometheus metric: `rate(http_requests_total{status=~"5.."}[5m])`
- Alerts triggered if > 1%

### 4. Request Success Rate
**Metric:** Percentage of requests completed without errors

**Measurement:**
```
Success Rate = (Successful Requests) / Total Requests × 100
```

**Collection Method:**
- Prometheus metric: `http_requests_total{status=~"2..|3.."}`

### 5. Throughput
**Metric:** Requests per second (RPS)

**Measurement:**
```
RPS = Number of requests / Time interval
```

**Collection Method:**
- Prometheus metric: `rate(http_requests_total[1m])`

### 6. Resource Utilization
**Metrics:**
- CPU utilization percentage
- Memory utilization percentage
- Database connection pool usage

**Collection Method:**
- Prometheus container metrics
- cAdvisor integration

## SLOs Definition

### Availability SLO
**Target:** ≥ 99% availability per month

**Definition:** The system should be available and responding to requests 99% of the time.

**Impact:** Maximum downtime of ~7.2 hours per month
- Unplanned downtime budget: 3-4 hours per month
- Planned maintenance: 1-2 hours per month

**Services Covered:**
- API Gateway (Nginx)
- All microservices (Auth, Product, User, Order, Chat, Payment)
- Database layer

### Latency SLO
**Target:** 
- p50: ≤ 100ms
- p95: ≤ 200ms
- p99: ≤ 500ms

**Definition:** 95% of requests should complete within 200ms

**Impact:** Affects user experience and satisfaction
- Slower requests: > 1s should be < 1% of traffic

**Services Covered:**
- All API endpoints
- Database queries

### Error Rate SLO
**Target:** ≤ 1% error rate

**Definition:** No more than 1 in 100 requests should result in a 5xx error

**Impact:** Service reliability
- Critical errors: ≤ 0.1%
- Non-critical errors: ≤ 1%

**Services Covered:**
- All microservices
- Database operations

### Request Success Rate SLO
**Target:** ≥ 99% request success rate

**Definition:** At least 99 out of 100 requests should succeed

**Impact:** Service completeness
- Failed requests should be retryable
- Graceful degradation for non-critical services

## SLO Tracking

### Monthly Calculation

```
Uptime % = (Total seconds in month - Downtime seconds) / Total seconds in month
```

### Error Budget

**Monthly Budget:**
- 99% SLO = 7.2 hours downtime per month
- 99.5% SLO = 3.6 hours downtime per month
- 99.9% SLO = 43.2 minutes downtime per month

### Consequences of SLO Breach

1. **Minor Breach (< 2%):**
   - Alert team
   - Post to on-call
   - Review cause

2. **Major Breach (> 5%):**
   - Executive notification
   - Incident postmortem
   - Root cause analysis
   - Remediation plan required

## Monitoring and Alerting

### Key Alerts

1. **Availability Alert**
   - Triggers: Availability < 95% over 5 minutes
   - Severity: Critical

2. **High Error Rate Alert**
   - Triggers: Error rate > 2% over 2 minutes
   - Severity: Warning

3. **High Latency Alert**
   - Triggers: p95 latency > 500ms over 5 minutes
   - Severity: Warning

4. **Service Down Alert**
   - Triggers: Service unreachable for 1 minute
   - Severity: Critical

### Reporting

- Weekly SLO report sent to stakeholders
- Monthly executive summary
- Quarterly trend analysis

## SLI/SLO Review

This document should be reviewed quarterly:
- Check if SLOs are achievable
- Update based on system changes
- Adjust based on incident patterns
- Validate against user experience

## Related Documents

- [Incident Response Guide](./incident-response-guide.md)
- [Capacity Planning Report](./capacity-planning-report.md)
- [Monitoring Setup](../monitoring/)
