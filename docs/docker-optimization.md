# Docker Optimization and Deployment

**Project:** IoT Sensor Monitoring Dashboard  
**Course:** CSE363 – Cloud Computing

## 1. Overview

The project uses Docker Compose to deploy a multi-container IoT Sensor Monitoring Dashboard on an AWS EC2 instance.

The architecture separates the application into four cooperating services:

| Service | Container Name | Responsibility |
|---|---|---|
| Database | iot_postgres | Stores sensor readings using PostgreSQL |
| Backend | iot_backend | Provides the FastAPI application and API endpoints |
| Frontend / Proxy | iot_nginx | Serves the dashboard and forwards API requests |
| Simulator | iot_simulator | Generates sensor readings and sends them to the backend |

## 2. Dockerfile Implementation

Student-authored Dockerfiles are used to build the backend and simulator images.

Both Python services use:

- `python:3.11-slim` as the base image.
- `pip install --no-cache-dir` to avoid retaining unnecessary package installation cache.
- Dependency installation before copying application source files, supporting more efficient Docker layer caching.

The project also uses PostgreSQL and Nginx images for the database and frontend proxy services.

## 3. Docker Compose and Networking

The `compose.yaml` file defines four services:

- `db`
- `backend`
- `nginx`
- `simulator`

All services communicate through the Docker Compose bridge network:

`iot-sensor-monitoring_default`

Only Nginx publishes a host port for external dashboard access.

The backend and PostgreSQL ports are not published to the host, reducing unnecessary external exposure.

## 4. Environment Configuration and Persistence

Environment variables are used to configure the application and database.

The PostgreSQL data directory is persisted through an EBS-backed bind mount:

| Host Path | Container Path |
|---|---|
| `/mnt/iot-data/postgres` | `/var/lib/postgresql/data` |

The database initialization SQL file is mounted read-only.

The project uses the `unless-stopped` restart policy for its services.

## 5. Health Checks and Service Dependencies

The project uses health checks to improve service startup reliability.

| Service | Health Check |
|---|---|
| PostgreSQL | `pg_isready` |
| Backend | HTTP request to `/health` |
| Nginx | No dedicated health check |
| Simulator | No dedicated health check |

The backend waits for PostgreSQL to become healthy before starting.

The simulator waits for the backend to become healthy.

Nginx depends on the backend starting, but it does not currently wait for the backend health condition.

## 6. Docker Image and Resource Measurements

The following measurements were collected from the deployed EC2 environment.

### Image Sizes

| Image | Reported Size |
|---|---:|
| Backend | 297 MB |
| Simulator | 192 MB |
| Python 3.11 Slim | 190 MB |
| PostgreSQL 16 Alpine | 435 MB |
| Nginx Alpine | 103 MB |

These are Docker-reported image sizes. They should not be interpreted as independent additional disk consumption because Docker images can share layers.

### Build Context Sizes

| Component | Build Context |
|---|---:|
| Backend | 52 KB |
| Simulator | 20 KB |

### Container Memory Usage

A representative `docker stats` measurement was:

| Container | Memory Usage |
|---|---:|
| Backend | 65.98 MiB |
| PostgreSQL | 32 MiB |
| Simulator | 21.4 MiB |
| Nginx | 4.016 MiB |
| **Total** | **123.396 MiB** |

These values are a snapshot of resource usage at the time of measurement and may change during operation.

## 7. Docker Quality Improvements

The project implements multiple improvements.

### Improvement 1: Lightweight Base Images

The Python services use `python:3.11-slim` instead of a full Python base image.

This reduces unnecessary base-image components and is suitable for a lightweight deployment.

### Improvement 2: Dependency Layer Caching

The Dockerfiles install dependencies before copying the application source code.

This allows Docker to reuse the dependency installation layer when application source files change but dependencies remain unchanged.

### Additional Improvements

- `.dockerignore` excludes unnecessary files such as `.git`, virtual environments, Python cache files, and `.env`.
- Health-based startup dependencies improve service readiness handling.
- Internal service ports are not unnecessarily published.
- Restart policies support automatic container restart after failures.

### Measurement Limitation

The project records actual image sizes, build-context sizes, and runtime memory usage.

However, a direct benchmark against full Python images was not performed. Therefore, no measured percentage reduction is claimed.

## 8. Troubleshooting and Recovery

The deployment was tested through container inspection, application logs, and controlled failure recovery.

The backend was intentionally stopped to simulate a service failure.

The API became unavailable during the failure.

The backend was then restarted using Docker Compose:

`sudo docker compose up -d backend`

After recovery:

- The backend returned to a healthy state.
- The API returned HTTP 200.
- The public dashboard endpoint returned HTTP 200.

The containers also restarted automatically after an EC2 reboot because of their configured restart policies.

## 9. Conclusion

Docker Compose provides a reproducible multi-container deployment for the IoT Sensor Monitoring Dashboard.

The project demonstrates:

- Student-authored Dockerfiles.
- Multi-container orchestration.
- Container networking.
- Persistent database storage.
- Health checks and restart policies.
- Image and runtime resource measurements.
- Logs, troubleshooting, and recovery.

The implementation satisfies the main Docker deployment objectives while leaving possible future improvements such as non-root execution and an Nginx health check.