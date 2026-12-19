# IoT Sensor Monitoring Dashboard

A cloud-based IoT Sensor Monitoring Dashboard designed to collect, store, monitor, and visualize environmental sensor readings from multiple rooms and facilities.

The system uses a containerized application deployed on **Amazon Web Services (AWS)**. It combines a Python sensor simulator, FastAPI backend, PostgreSQL database, and web dashboard to provide centralized environmental monitoring.

**Project Status: Deployed on AWS – R1 to R8 Implementation Completed**

---

## 1. Project Overview

The IoT Sensor Monitoring Dashboard is a cloud computing project that demonstrates the design, deployment, security, and operation of a containerized application on AWS.

The system monitors environmental parameters, including:

- Temperature
- Humidity
- CO₂ Concentration

A Python-based IoT simulator generates sensor readings and sends them to the FastAPI backend. The backend validates and stores the readings in PostgreSQL, while the web dashboard displays the collected data.

The application is deployed on an Amazon EC2 instance and uses AWS storage, identity management, and backup services to support persistence, security, and recovery.

---

## 2. Project Objectives

- Collect environmental readings from multiple simulated IoT sensors.
- Provide centralized monitoring of different rooms and facilities.
- Store sensor readings in a structured PostgreSQL database.
- Visualize environmental data through a web dashboard.
- Deploy a containerized application on AWS.
- Implement persistent storage using Amazon EBS.
- Configure secure cloud backups using Amazon S3.
- Apply IAM least-privilege access control.
- Automate cloud operations using AWS CLI.
- Monitor application health, resource usage, and operational costs.
- Test application recovery and data restoration.

---

## 3. Target Users

### Facility Managers

The primary users of the system are facility managers who need to:

- Monitor environmental conditions across multiple locations.
- Track temperature, humidity, and CO₂ levels.
- Review historical sensor readings.
- Compare environmental conditions between facilities.
- Access monitoring data through a centralized dashboard.

---

## 4. Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Backend development and sensor simulation |
| FastAPI | Backend REST API |
| PostgreSQL | Relational database |
| HTML, CSS, JavaScript | Frontend development |
| Chart.js | Data visualization |
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |
| Nginx | Web server and reverse proxy |
| AWS EC2 | Cloud application hosting |
| AWS VPC | Network isolation and configuration |
| AWS EBS | Persistent database storage |
| AWS S3 | Cloud backups and object versioning |
| AWS IAM | Identity and access management |
| AWS CLI | Cloud operations and backup automation |

---

## 5. System Architecture

The application consists of four main Docker services:

- **Nginx:** Serves the dashboard and forwards API requests.
- **FastAPI Backend:** Processes requests and communicates with the database.
- **PostgreSQL:** Stores sensor information and readings.
- **Sensor Simulator:** Generates and submits environmental readings.
### Cloud Architecture Diagram

The following diagram illustrates the complete AWS cloud architecture,
including the VPC, EC2 instance, Docker Compose services, EBS storage,
IAM role, and Amazon S3 integration.

 <p align="center">
  <img
    src="docs/images/cloud-architecture.webp.jpg"
    alt="IoT Sensor Monitoring Dashboard - AWS Cloud Architecture"
    width="100%"
  />
</p>

### Data Flow

```text
       IoT Sensor Simulator
                |
                v
         FastAPI Backend
                |
                v
        PostgreSQL Database
                |
                v
         FastAPI Backend
                |
                v
              Nginx
                |
                v
         Web Dashboard
                |
                v
        Facility Manager
```

The services communicate through Docker's internal network. Nginx acts as the web entry point, while the backend and database are not directly exposed to the public internet in the AWS deployment.

### AWS Infrastructure

The application is hosted on an Ubuntu EC2 instance inside a custom VPC.

The infrastructure includes:

- Custom VPC with public and private subnets.
- Internet Gateway and route tables.
- Security groups controlling network access.
- EC2 instance running Docker Compose.
- Separate encrypted EBS volume for PostgreSQL data.
- Amazon S3 bucket for database backups.
- IAM role attached to EC2 for secure AWS access.

---

## 6. AWS Project Requirements (R1–R8)

The project implements the following cloud computing requirements:

| Requirement | Description | Status |
|---|---|---|
| R1 – EC2 Deployment | Deploying the application on an Ubuntu EC2 instance. | Completed |
| R2 – VPC & Networking | Custom VPC, subnets, route tables, Internet Gateway, and security groups. | Implemented |
| R3 – IAM | EC2 IAM role with least-privilege permissions and access validation. | Completed |
| R4 – EBS Storage | Persistent PostgreSQL storage, EBS snapshots, and restore validation. | Completed |
| R5 – Amazon S3 | Private backup bucket, versioning, encryption, and presigned URL testing. | Completed |
| R6 – Docker & Compose | Multi-container deployment, image optimization, health checks, and restart policies. | Implemented |
| R7 – AWS CLI | AWS CLI operations and reusable PostgreSQL backup-to-S3 script. | Completed |
| R8 – Monitoring & Cost | Resource monitoring, logs, recovery testing, and cost review. | Implemented |

### R1 – EC2 Deployment
- Ubuntu 24.04 EC2 instance.
- Dockerized application deployment.
- Public web access through the configured web entry point.

### R2 – VPC & Networking
- Custom VPC with CIDR `10.0.0.0/16`.
- Public and private subnet configuration.
- Internet Gateway and route table configuration.
- Security group rules controlling inbound traffic.
- External connectivity tests for application and restricted ports.

### R3 – IAM
- EC2 instance role: `IoTBackupS3Policy`.
- Least-privilege S3 permissions.
- Temporary role credentials instead of permanent access keys.
- Positive and negative permission tests.

### R4 – EBS Storage
- Separate 5 GiB encrypted gp3 EBS data volume.
- PostgreSQL data stored on the mounted EBS volume.
- Persistence validation after container recreation.
- EBS snapshot creation and restore testing.

### R5 – Amazon S3
- Private S3 backup bucket.
- Block Public Access enabled.
- Versioning enabled.
- Server-side encryption (SSE-S3).
- Previous object version retrieval.
- Presigned URL demonstration.

### R6 – Docker & Compose
- Four cooperating Docker services.
- Docker Compose orchestration.
- Non-root application users.
- `.dockerignore` configuration.
- Health checks and restart policies.
- Backend image size optimization.

### R7 – AWS CLI
- AWS STS identity verification.
- S3 upload and download operations.
- Object metadata and version inspection.
- Reusable PostgreSQL backup script.

### R8 – Monitoring & Cost
- EC2 status and resource monitoring.
- Docker health checks and container logs.
- Failure and automatic recovery testing.
- AWS cost and resource review.
- Cleanup planning.

---

## 7. Docker Optimization and Reliability

Several improvements were applied to the Docker configuration:

- Added `.dockerignore` files to reduce unnecessary build context.
- Configured backend and simulator containers to run as non-root users.
- Removed unnecessary optional Uvicorn dependencies.
- Configured health checks for PostgreSQL, FastAPI, and Nginx.
- Applied restart policies to support automatic recovery.

### Measured Optimization

The backend Docker image size was reduced:

| Measurement | Image Size |
|---|---:|
| Before optimization | 297 MB |
| After optimization | 267 MB |
| Reduction | 30 MB (~10.1%) |

A backend failure test was also performed to verify Docker's automatic restart behavior.

---

## 8. Persistent Storage and Backup Strategy

PostgreSQL data is stored on a separate EBS volume mounted at:

```text
/mnt/iot-storage
```

The PostgreSQL container uses a bind mount to store its database files on this persistent volume.

The backup strategy includes:

1. Creating PostgreSQL database dumps.
2. Storing backup files on EBS.
3. Uploading backups to Amazon S3.
4. Using S3 Versioning to preserve earlier object versions.
5. Validating backup retrieval.
6. Creating and testing EBS snapshot restoration.

---

## 9. AWS CLI Automation

A reusable backup script is available at:

```text
scripts/backup_to_s3.sh
```

The script performs the following operations:

- Verifies the active AWS identity.
- Creates a PostgreSQL custom-format backup.
- Checks that the backup file is not empty.
- Uploads the backup to Amazon S3.
- Verifies the uploaded object.

The script uses the EC2 IAM role and does not require permanent AWS access keys.

---

## 10. Monitoring and Operational Validation

The system was validated through:

- Docker Compose service status.
- Application and database health endpoints.
- Container logs.
- Docker resource usage.
- Linux memory and disk monitoring.
- EC2 instance status checks.
- Backend failure and automatic recovery testing.
- EBS persistence and snapshot restoration.
- S3 backup and version retrieval.

---

## 11. Project Structure

```text
iot-sensor-monitoring/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── routes/
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
│
├── simulator/
│   ├── simulator.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
│
├── frontend/
│   ├── index.html
│   ├── css/
│   └── js/
│
├── nginx/
│   └── nginx.conf
│
├── database/
│   └── init.sql
│
├── scripts/
│   └── backup_to_s3.sh
│
├── .env.example
├── .gitignore
└── compose.yaml
```

---

## 12. Running the Project Locally

### Prerequisites

- Docker Desktop
- Git
- Visual Studio Code

### Clone the Repository

```bash
git clone https://github.com/E-T-H-A-R-21/iot-sensor-monitoring.git
cd iot-sensor-monitoring
```

### Configure Environment Variables

Create a local `.env` file using `.env.example` as a reference, then configure the required database settings.

Do not commit `.env` or real credentials to GitHub.

### Start the Application

```bash
docker compose up -d
```

### Check Running Services

```bash
docker compose ps
```

### View Logs

```bash
docker compose logs -f
```

### Stop the Application

```bash
docker compose down
```

Do not use `docker compose down -v` if you need to preserve Docker-managed volumes.

---

## 13. Repository

**GitHub Repository:**

https://github.com/E-T-H-A-R-21/iot-sensor-monitoring

---

## 14. Team Organization

| Team Member | Area / Responsibility |
|---|---|
| Ethar Ahmed Mohamed | Solution Architect / Researcher |
| Juwaireyah Mohamed | AWS Compute & Networking |
| Abdelrahman Khalil | AWS Compute & Networking |
| Sarah Ahmed Mohamed | Identity & Storage |
| Fares Ayman Soliman | Docker & Deployment |
| Rawan Osama Fares | Automation & Cost |
| Mohab Yasser Mustafa | Testing & Documentation |

---

## 15. Academic Context

This project was developed as part of a Cloud Computing course.

It demonstrates practical implementation of cloud infrastructure, containerization, networking, persistent storage, IAM security, backup automation, monitoring, and operational recovery using Amazon Web Services.