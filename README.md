# IoT Sensor Monitoring Dashboard

A cloud-based IoT Sensor Monitoring Dashboard designed to collect, store, monitor, and visualize environmental sensor readings from multiple rooms and facilities.

The system aims to help facility managers monitor environmental conditions, track sensor readings, and analyze historical data through a centralized dashboard.

**Project Status:** Under Development 🚧

---

## 1. Project Overview

The IoT Sensor Monitoring Dashboard is a cloud computing project that focuses on monitoring environmental conditions using simulated IoT sensors.

The system collects sensor readings such as:

- Temperature
- Humidity
- CO₂ Concentration

The collected data is sent to a backend API, stored in a PostgreSQL database, and displayed through a web-based dashboard.

The project will initially be developed and tested locally using Docker before being deployed on Amazon Web Services (AWS).

## 2. Project Objectives

- Collect environmental readings from multiple IoT sensors.
- Provide centralized monitoring of different rooms and facilities.
- Store sensor readings in a structured database.
- Visualize real-time and historical sensor data.
- Generate daily CSV reports and backups.
- Deploy the application using AWS cloud infrastructure.
- Explore cloud storage, security, scalability, and availability.

## 3. Target Users

**Facility Managers**

The primary users of the system will be facility managers who need to:

- Monitor environmental conditions across different locations.
- Track temperature, humidity, and CO₂ levels.
- Review historical sensor readings.
- Compare environmental conditions between facilities.
- Access exported monitoring reports.

## 4. Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Backend and IoT simulation |
| FastAPI | Backend REST API |
| PostgreSQL | Relational database |
| HTML, CSS, JavaScript | Frontend development |
| Chart.js | Data visualization |
| Docker | Containerization |
| Docker Compose | Multi-container orchestration |
| Nginx | Web server and reverse proxy |
| AWS EC2 | Cloud application hosting |
| AWS EBS | Persistent database storage |
| AWS S3 | Cloud storage and backups |
| AWS IAM | Access and permission management |

## 5. System Architecture

The planned system follows this data flow:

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
   Web Dashboard
        |
        v
   Facility Manager
```

The application will initially run locally using Docker Compose.

After validating the local implementation, the system will be deployed to AWS.

## 6. Project Structure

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
│   │       ├── readings.py
│   │       ├── sensors.py
│   │       └── exports.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── simulator/
│   ├── simulator.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── index.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── dashboard.js
│
├── nginx/
│   └── nginx.conf
│
├── database/
│   └── init.sql
│
├── .env.example
├── .gitignore
└── compose.yaml
```

## 7. Development Roadmap

The project will be developed through the following stages:

- [x] Project folder structure.
- [x] Git repository initialization.
- [x] Public GitHub repository creation.
- [ ] Database schema design.
- [ ] FastAPI backend development.
- [ ] IoT sensor simulator implementation.
- [ ] Web dashboard development.
- [ ] Docker configuration and integration.
- [ ] Local system testing.
- [ ] AWS cloud deployment.
- [ ] Cloud storage and backup implementation.
- [ ] Final testing and documentation.

## 8. Getting Started

The project is currently under development.

The initial setup requires:

- Python
- Docker Desktop
- Git
- Visual Studio Code

Installation and execution instructions will be added after the local application implementation is completed.

## 9. Repository

GitHub: https://github.com/E-T-H-A-R-21/iot-sensor-monitoring

---

**Note:** This project is developed as part of a Cloud Computing course.