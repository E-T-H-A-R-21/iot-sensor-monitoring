# Independent Research and Engineering Decisions

**Project:** IoT Sensor Monitoring Dashboard  
**Course:** CSE363 – Cloud Computing  
**AWS Region:** us-east-1

## 1. Introduction

This document presents the main engineering decisions made during the design and deployment of the IoT Sensor Monitoring Dashboard.

Each decision compares feasible alternatives using practical criteria such as cost, security, performance, maintainability, and suitability for the project.

The decisions are supported by implementation evidence, measurements, and official technical documentation.

---

## 2. Decision One: EBS vs. S3 for Data Storage

### Decision Question
Where should the application store its operational database data and backup files?

### Alternatives

**Option A – Amazon EBS**
- Provides persistent block storage attached to EC2.
- Suitable for database files requiring frequent read and write operations.
- Can be backed up using EBS snapshots.

**Option B – Amazon S3**
- Provides scalable object storage.
- Suitable for files, exports, and backup objects.
- Supports object versioning and controlled access through presigned URLs.

### Comparison

| Criterion | EBS | S3 |
|---|---|---|
| Storage type | Block storage | Object storage |
| Database workload | Suitable | Not a direct database filesystem replacement |
| File sharing | Requires attachment to compute | Accessible through APIs |
| Versioning | Snapshot-based recovery | Object versioning |
| Main use in this project | PostgreSQL data | CSV backups |

### Evidence

**Measured / Implemented:**
- A separate 8 GB EBS data volume was attached to EC2.
- The volume was mounted at `/mnt/iot-data`.
- PostgreSQL data was stored using a bind mount at `/mnt/iot-data/postgres`.
- Database records remained available after container recreation and EC2 reboot.
- An EBS snapshot was restored to a temporary volume and tested using PostgreSQL.
- An S3 backup object of approximately 1.1 KB was uploaded and retrieved.
- S3 versioning was enabled, and an older object version was successfully restored.
- Block Public Access was enabled.

### Selected Solution

A combination of EBS and S3 was selected.

EBS stores active PostgreSQL database files because the database requires persistent block storage. S3 stores CSV backup files because object storage supports versioning and controlled retrieval.

### Limitations

EBS is attached to an EC2 instance and is not intended to replace shared object storage. S3 is not used as the live PostgreSQL data directory.

### Sources
- AWS EBS Documentation: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/storage_ebs.html
- AWS S3 User Guide: https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html
- AWS EBS Snapshot Restore: https://docs.aws.amazon.com/ebs/latest/userguide/ebs-restoring-volume.html

---

## 3. Decision Two: Single Container vs. Multi-Container Architecture

### Decision Question
Should the complete application run inside one container or should its components run as separate cooperating services?

### Alternatives

**Option A – Single Container**
- Runs multiple application components together.
- Simpler initial configuration.
- Makes independent service management and troubleshooting more difficult.

**Option B – Multi-Container Docker Compose**
- Separates the application into independent services.
- Provides service-to-service communication through Compose networking.
- Allows individual services to be restarted and maintained independently.

### Comparison

| Criterion | Single Container | Multi-Container |
|---|---|---|
| Service separation | Limited | Clear separation |
| Troubleshooting | More difficult | Per-service logs |
| Independent restart | Limited | Supported |
| Networking | Internal processes | Compose network |
| Configuration | Simpler initially | Requires Compose configuration |
| Maintainability | Less flexible | More flexible |

### Evidence

**Implemented:**
The project uses four cooperating services:

1. PostgreSQL database.
2. FastAPI backend.
3. Nginx frontend/reverse proxy.
4. Sensor simulator.

All services communicate through a Docker Compose bridge network.

Only Nginx publishes a host port. PostgreSQL and the backend are not directly published to the public internet.

**Measured / Tested:**
- All four containers were running successfully.
- PostgreSQL and backend health checks reported healthy.
- Backend logs showed successful reading requests.
- The backend was stopped intentionally and then recovered independently.
- The application became reachable again after recovery.

### Selected Solution

Docker Compose with multiple containers was selected because it separates application responsibilities and supports independent service management.

### Limitations

Multiple containers require additional configuration, networking, and resource management. They also share the resources of the same EC2 instance, so this design does not provide host-level high availability.

### Sources
- Docker Compose Documentation: https://docs.docker.com/compose/
- Docker Compose Startup Order: https://docs.docker.com/compose/how-tos/startup-order/

---

## 4. Decision Three: Public vs. Private Subnet Placement

### Decision Question
How should the application infrastructure be placed within the VPC to provide external application access while protecting internal services?

### Alternatives

**Option A – Public Subnet**
- Supports internet connectivity through an Internet Gateway route.
- Appropriate for resources that must receive external traffic.
- Requires carefully configured security groups.

**Option B – Private Subnet**
- Does not have a direct route to the Internet Gateway.
- Reduces direct internet exposure.
- Requires additional connectivity arrangements for resources that need outbound internet access.

### Comparison

| Criterion | Public Subnet | Private Subnet |
|---|---|---|
| Direct internet connectivity | Possible through IGW | No direct IGW route |
| Public application access | Suitable | Requires additional networking |
| Exposure | Higher if poorly secured | Lower |
| Internet-facing workloads | Suitable with restrictions | Not directly accessible |
| Typical use | Public application tier | Internal services |

### Evidence

**Implemented:**
- A custom VPC was created with CIDR `10.0.0.0/16`.
- Public subnet: `10.0.0.0/20`.
- Private subnet: `10.0.128.0/20`.
- The public route table contains a route to the Internet Gateway.
- The private route table contains only the local VPC route.
- EC2 runs in the public subnet.
- The EC2 instance hosts the complete Docker Compose stack.

**Important Architecture Clarification:**

The PostgreSQL database is isolated inside a Docker container on the EC2 instance. It is not deployed on a separate EC2 instance in the private subnet.

Its port is not published to the EC2 host, and the Security Group has no inbound PostgreSQL rule.

**Measured / Tested:**
- The public application endpoint responded successfully.
- External access to ports 5432 and 8000 was blocked.
- HTTP access through port 80 was successful.

### Selected Solution

The single-EC2 architecture in the public subnet was selected because the application needs internet access and the project requires a working deployment using the permitted AWS Academy environment.

The private subnet was created and configured for internal-tier placement without a direct Internet Gateway route.

### Limitations

The database shares the EC2 host with the application containers. A production deployment could place the database on a separate private EC2 instance or use a managed database service, subject to cost and permissions.

### Sources
- AWS VPC Subnets: https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html
- AWS Internet Gateway: https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html

---

## 5. Decision Four: Python Slim vs. Full Base Image

### Decision Question
Which Python base image is more appropriate for the project's backend and simulator containers?

### Alternatives

**Option A – Full Python Image**
- Includes a broader set of operating system tools and packages.
- Can simplify some development and debugging tasks.
- Usually requires more storage.

**Option B – Python Slim Image**
- Provides a smaller base image.
- Reduces unnecessary packages.
- Requires explicitly installing any additional system dependencies.

### Comparison

| Criterion | Full Image | Slim Image |
|---|---|---|
| Base image size | Generally larger | Generally smaller |
| Included tools | More | Fewer |
| Deployment footprint | Higher | Lower |
| Dependency management | More preinstalled tools | More explicit |
| Suitability | General development | Lightweight deployment |

### Evidence

**Implemented:**
The backend and simulator use `python:3.11-slim`.

Both Dockerfiles install Python dependencies using `pip install --no-cache-dir`.

The Docker build contexts were measured:

| Component | Build Context |
|---|---:|
| Backend | 52 KB |
| Simulator | 20 KB |

**Measured Docker Image Sizes:**

| Image | Reported Size |
|---|---:|
| Backend | 297 MB |
| Simulator | 192 MB |
| Python 3.11 Slim | 190 MB |

These are reported local Docker image sizes, not a direct benchmark against the full Python image.

### Selected Solution

Python Slim was selected because it provides a lightweight base suitable for the project's deployment requirements.

### Limitations

A direct full-versus-slim build benchmark was not performed. Actual image size depends on installed dependencies and application files.

### Sources
- Official Python Docker Images: https://hub.docker.com/_/python
- Docker Build Best Practices: https://docs.docker.com/build/building/best-practices/

---

## 6. Additional Engineering Decision: Health-Based Startup

### Decision Question
Should services start based only on container startup order or wait until their dependencies become healthy?

### Alternatives

**Option A – Basic Startup Order**
- Starts dependent services after the dependency container starts.
- Does not guarantee that the dependency is ready to accept requests.

**Option B – Health-Based Startup**
- Uses health checks to verify service readiness.
- Allows dependent services to wait for a healthy dependency.

### Evidence

The project implements:

- PostgreSQL health check using `pg_isready`.
- Backend health check using its `/health` endpoint.
- Backend dependency on PostgreSQL with `condition: service_healthy`.
- Simulator dependency on the backend with `condition: service_healthy`.

Nginx depends on the backend startup, but does not currently wait for its healthy condition.

### Selected Solution

Health-based startup was selected for PostgreSQL, backend, and simulator dependencies to reduce startup-related failures.

### Limitations

Health checks do not guarantee application availability under every failure scenario. They must be combined with monitoring, logs, and recovery procedures.

### Source
- Docker Compose Startup Order: https://docs.docker.com/compose/how-tos/startup-order/

---

## 7. Conclusion

The project uses a combination of AWS infrastructure and Docker technologies selected according to the application's requirements.

The main decisions are supported by implementation evidence and practical tests.

The selected architecture provides:

- Persistent database storage using EBS.
- Backup and versioning using S3.
- Separation of application components using Docker Compose.
- Controlled public access through VPC networking and Security Groups.
- Lightweight Python deployment images.
- Health-based service startup.

The design is appropriate for the project's MVP scope. Further production improvements could include separating the database into a private tier, adding HTTPS, and introducing host-level redundancy.