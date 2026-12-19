# IoT Sensor Monitoring Dashboard

A cloud-based IoT Sensor Monitoring Dashboard designed to collect, store, monitor, and visualize environmental sensor readings from multiple rooms and facilities.

The system uses a containerized application deployed on **Amazon Web Services (AWS)**. It combines a Python sensor simulator, FastAPI backend, PostgreSQL database, and web dashboard to provide centralized environmental monitoring.

**Project Status: Deployed on AWS – R1 to R8 Implementation and Validation Completed**

---

## 1. Project Overview

The IoT Sensor Monitoring Dashboard is a cloud computing project that demonstrates the design, deployment, security, and operation of a containerized application on AWS.

The system monitors environmental parameters, including:

- Temperature
- Humidity
- CO₂ concentration

A Python-based IoT simulator generates sensor readings and sends them to the FastAPI backend. The backend validates and stores the readings in PostgreSQL, while the web dashboard displays the collected data.

The application is deployed on an Amazon EC2 instance and uses AWS storage, identity management, and backup services to support persistence, security, and recovery.

---

## 2. Project Objectives

- Collect environmental readings from multiple simulated IoT sensors.
- Provide centralized monitoring of different rooms and facilities.
- Store sensor readings in a PostgreSQL database.
- Visualize environmental data through a web dashboard.
- Deploy a containerized application on AWS.
- Implement persistent storage using Amazon EBS.
- Configure cloud backups using Amazon S3.
- Apply IAM-based access control.
- Automate cloud auditing using AWS CLI.
- Monitor application health and resource usage.
- Estimate operational costs and plan resource cleanup.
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
| AWS CLI | Cloud resource auditing and operations |

---

## 5. System Architecture

The application consists of four cooperating Docker Compose services:

- **Nginx:** Serves the dashboard and forwards API requests.
- **FastAPI Backend:** Processes API requests and communicates with PostgreSQL.
- **PostgreSQL:** Stores sensor information and readings.
- **Sensor Simulator:** Generates and submits environmental readings.

### Cloud Architecture Diagram

The following diagram illustrates the AWS cloud architecture, including the VPC, EC2 instance, Docker Compose services, EBS storage, IAM role, and Amazon S3 integration.

<p align="center">
  <img
    src="docs/images/cloud-architecture.webp.jpg"
    alt="IoT Sensor Monitoring Dashboard - AWS Cloud Architecture"
    width="100%"
  />
</p>

### Application Data Flow

```text
Sensor Simulator
       |
       | POST sensor readings
       v
 FastAPI Backend
       |
       | Store and retrieve data
       v
 PostgreSQL Database

 User Browser
       |
       v
      Nginx
       |
       | Dashboard and API requests
       v
 FastAPI Backend
       |
       v
 PostgreSQL Database
```

The services communicate through Docker's internal network. Nginx is the public web entry point. The database and backend are not directly exposed through public host ports.

### AWS Infrastructure

The application is hosted on an Ubuntu EC2 instance inside a custom VPC in **AWS Region `us-east-1`**.

The infrastructure includes:

- Custom VPC with CIDR `10.0.0.0/16`.
- Public and private subnet configuration.
- Internet Gateway and route tables.
- Security groups controlling inbound traffic.
- EC2 instance running Docker Compose in the public subnet.
- Separate 8 GiB gp3 EBS data volume mounted at `/mnt/iot-data`.
- PostgreSQL data stored persistently under `/mnt/iot-data/postgres`.
- Amazon S3 bucket for database backup storage.
- Pre-provisioned `LabRole` IAM role attached to EC2.

**Deployment note:** PostgreSQL runs as a Docker container on the EC2 instance. The private subnet is configured as part of the VPC architecture, but the database container is not deployed on a separate private-subnet instance.

---

## 6. AWS Project Requirements (R1–R8)

| Requirement | Description | Status |
|---|---|---|
| R1 – EC2 Deployment | Deploying the application on an Ubuntu EC2 instance. | Completed and tested |
| R2 – VPC & Networking | Custom VPC, subnets, route tables, Internet Gateway, and security groups. | Implemented and tested |
| R3 – IAM | EC2 IAM role and allowed/denied permission validation. | Completed and tested |
| R4 – EBS Storage | Persistent PostgreSQL storage, snapshots, and restore validation. | Completed and tested |
| R5 – Amazon S3 | Private backup bucket, versioning, encryption, and presigned URL testing. | Completed and tested |
| R6 – Docker & Compose | Multi-container deployment, image configuration, health checks, and restart policies. | Implemented and tested |
| R7 – AWS CLI | AWS CLI operations and reusable audit script. | Completed and tested |
| R8 – Monitoring & Cost | Resource monitoring, logs, recovery testing, cost review, and cleanup planning. | Implemented and tested |

### R1 – EC2 Deployment

- Ubuntu 24.04 EC2 instance.
- Dockerized application deployment.
- Public dashboard access through Nginx.
- Application and API health validation.

### R2 – VPC & Networking

- Custom VPC with CIDR `10.0.0.0/16`.
- Public and private subnet configuration.
- Internet Gateway and route table configuration.
- Security groups controlling inbound traffic.
- Port 80 verified as publicly reachable.
- Database port 5432 and backend port 8000 verified as not publicly reachable.

### R3 – IAM

- EC2 uses the pre-provisioned AWS Academy `LabRole`.
- Temporary IAM role credentials are used instead of permanent access keys.
- Allowed operation: `ec2:DescribeInstances`.
- Restricted operation: `iam:CreateUser`, denied by the Learner Lab permissions.

### R4 – EBS Storage

- Separate 8 GiB gp3 EBS data volume.
- Volume mounted at `/mnt/iot-data`.
- PostgreSQL data stored under `/mnt/iot-data/postgres`.
- Persistence validated after container recreation and EC2 reboot.
- EBS snapshot created and successfully tested through a separate restore volume.

### R5 – Amazon S3

- Private S3 backup bucket.
- Block Public Access enabled.
- Versioning enabled.
- Server-side encryption using AES256.
- Previous object version retrieved successfully.
- Presigned URL access tested successfully.

### R6 – Docker & Compose

- Four cooperating Docker services.
- Docker Compose orchestration.
- Internal service communication through the Compose network.
- Only Nginx publishes the public web port.
- `.dockerignore` configuration.
- Health checks for PostgreSQL and backend.
- Restart policies for service recovery.
- Backend failure and recovery validation.

### R7 – AWS CLI

- AWS STS identity verification.
- EC2 instance inspection.
- EBS volume and snapshot inspection.
- S3 versioning and object metadata inspection.
- Reusable audit script: `scripts/aws-audit.sh`.

### R8 – Monitoring & Cost

- EC2 instance status and resource monitoring.
- Docker health checks and container logs.
- Linux memory and disk monitoring.
- Backend failure and recovery testing.
- EBS persistence and snapshot restoration.
- S3 backup retrieval validation.
- Monthly cost estimation.
- Resource cleanup planning.

---

## 7. Docker Optimization and Reliability

Several improvements were applied to the Docker configuration:

- Added `.dockerignore` files to reduce unnecessary build context.
- Used Python slim-based images where applicable.
- Configured dependency installation and image build contexts.
- Added health checks for PostgreSQL and FastAPI.
- Configured backend startup to wait for database health.
- Configured the simulator to wait for backend health.
- Applied restart policies to support service recovery.
- Kept internal database and backend ports unpublished on the EC2 host.

### Observed Docker Resource Usage

Representative container memory usage recorded during testing:

| Container | Observed Memory Usage |
|---|---:|
| Backend | 65.98 MiB |
| PostgreSQL | 32 MiB |
| Simulator | 21.4 MiB |
| Nginx | 4.016 MiB |
| **Total** | **123.396 MiB** |

The measurements represent an observed runtime snapshot and may vary with workload.

Additional Docker configuration details and optimization decisions are documented in:

`docs/docker-optimization.md`

---

## 8. Persistent Storage and Backup Strategy

PostgreSQL data is stored on a separate EBS volume mounted at:

```text
/mnt/iot-data
```

The PostgreSQL container uses a bind mount:

```text
/mnt/iot-data/postgres:/var/lib/postgresql/data
```

The backup and recovery strategy includes:

1. Creating PostgreSQL database backups.
2. Storing persistent database files on EBS.
3. Uploading backup objects to Amazon S3.
4. Using S3 Versioning to preserve earlier object versions.
5. Validating backup retrieval using object versions and presigned URLs.
6. Creating EBS snapshots.
7. Testing snapshot restoration using a temporary volume.

---

## 9. AWS CLI Automation

A reusable AWS resource audit script is available at:

```text
scripts/aws-audit.sh
```

The script performs operations including:

- Verifying the active AWS identity.
- Inspecting EC2 instance information.
- Checking EBS volume information.
- Checking snapshot status.
- Inspecting S3 versioning.
- Checking backup object metadata.

The script uses the EC2 IAM role and does not require permanent AWS access keys.

---

## 10. Monitoring and Operational Validation

The system was validated through:

- Docker Compose service status.
- Application and database health checks.
- Container logs.
- Docker resource usage.
- Linux memory and disk monitoring.
- EC2 instance status checks.
- Backend failure and recovery testing.
- EBS persistence and snapshot restoration.
- S3 backup and version retrieval.
- AWS CLI resource auditing.

### Test Results

| Test ID | Test Area | Result |
|---|---|---|
| T1 | Dashboard Reachability | PASS |
| T2 | Container Cooperation | PASS |
| T3 | EBS Data Persistence | PASS |
| T4 | S3 Backup Protection | PASS |
| T5 | EBS Snapshot Restore | PASS |
| T6 | Network and IAM Security | PASS |
| T7 | AWS CLI Automation | PASS |
| T8 | Failure and Recovery | PASS |

Detailed test procedures and results are available in:

`docs/test-evidence.md`

---

## 11. Project Documentation

Additional project documentation is available under `docs/`:

| File | Description |
|---|---|
| `independent-research.md` | Architecture alternatives, decisions, and research |
| `docker-optimization.md` | Docker configuration and optimization analysis |
| `cost-analysis.md` | Estimated AWS monthly operating costs |
| `cleanup-plan.md` | AWS resource review and cleanup procedure |
| `test-evidence.md` | R1–R8 testing procedures and results |
| `images/` | Project architecture diagram and supporting images |

---

## 12. Project Structure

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
│   └── aws-audit.sh
│
├── docs/
│   ├── images/
│   ├── independent-research.md
│   ├── docker-optimization.md
│   ├── cost-analysis.md
│   ├── cleanup-plan.md
│   └── test-evidence.md
│
├── .env.example
├── .gitignore
└── compose.yaml
```

---

## 13. Running the Project Locally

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

Create a local `.env` file using `.env.example` as a reference, then configure the required environment variables.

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

## 14. Repository

**GitHub Repository:**

https://github.com/E-T-H-A-R-21/iot-sensor-monitoring

---

## 15. Team Organization

| Team Member | Area / Responsibility |
|---|---|
| Ethar Ahmed Mohamed | Solution Architect / Researcher |
| Juwaireyah Mohamed | AWS Compute & Networking |
| Sarah Ahmed Mohamed | Identity & Storage |
| Fares Ayman Soliman | Docker & Deployment |
| Rawan Osama Fares | Automation & Cost |
| Mohab Yasser Mustafa | Testing & Documentation |

---

## 16. Academic Context

This project was developed as part of a Cloud Computing course.

It demonstrates practical implementation of cloud infrastructure, containerization, networking, persistent storage, IAM security, backup validation, automation, monitoring, and operational recovery using Amazon Web Services.