# SRE Assignment 4-5

## Description
A simple containerized microservice stack including:
- **Nginx** + Frontend
- **Backend Services:** `auth-service`, `product-service`, `user-service`, and `order-service`
- **Database:** PostgreSQL
- **Monitoring:** Prometheus and Grafana
- **Infrastructure:** Terraform

## Local Setup
1. **Navigate to the project root:**
   ```powershell
   cd C:\SRE\sre_assignment4-5
Launch the stack:

PowerShell
docker-compose up --build -d
Access endpoints:

Frontend: http://localhost

Prometheus: http://localhost:9090

Grafana: http://localhost:3000

Terraform
Navigate to the terraform folder:

PowerShell
cd terraform
Initialization and Plan:

PowerShell
terraform init
terraform plan
Apply Deployment:

PowerShell
terraform apply
Notes
Database Connection: The order-service connects to PostgreSQL via the DATABASE_URL environment variable.

Incident Simulation: To simulate a simple incident, temporarily change the DATABASE_URL to an incorrect host and restart the order-service.

Outputs: The outputs.tf file is configured to output the Public IP address for the deployed AWS instance.