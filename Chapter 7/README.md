# Chapter 7 – Containerizing a Python Application

## Project: Smart City Flood Alert API

### Overview
This project demonstrates how to containerize a Python Flask application using Docker.

The application provides flood-risk information for different city districts through HTTP endpoints. Docker packages the application and its dependencies into an image so it can run in an isolated container.

### Concepts Implemented

| Concept | Implementation |
|---|---|
| Flask application | Provides the flood monitoring API. |
| requirements.txt | Lists the Python dependencies. |
| Base image (FROM) | Uses an official Python image. |
| WORKDIR | Sets the working directory inside the container. |
| COPY | Copies application files into the image. |
| RUN | Installs Flask inside the image. |
| EXPOSE | Documents the application's container port. |
| CMD | Starts the Flask application. |
| Docker build | Creates the application image. |
| Docker run | Starts the application container. |
| Port mapping | Makes the API accessible from the host machine. |

### Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Checks API status. |
| `/districts` | Displays all monitored districts. |
| `/risk/Harbor-District` | Returns the flood-risk analysis for Harbor District. |

### Requirements
- Python 3
- Flask
- Docker Desktop or another Docker Engine installation

### Install Dependencies Locally (Optional)

```powershell
python -m pip install -r ".\Chapter 7\requirements.txt"
```

### Building the Docker Image

Run from the main repository directory:

```powershell
docker build -t smart-city-flood-api:1.0 ".\Chapter 7"
```

### Running the Container

```powershell
docker run -d --name flood-api -p 5000:5000 smart-city-flood-api:1.0
```

### Testing the Application

Open these URLs in a browser:

- http://localhost:5000/
- http://localhost:5000/districts
- http://localhost:5000/risk/Harbor-District

### Expected Results
The application returns JSON responses containing:
- API status.
- District sensor readings.
- Flood-risk scores.
- Risk classifications such as LOW, MODERATE, HIGH, and CRITICAL.

### Learning Outcome
This implementation demonstrates how Docker images and containers package Python applications with their dependencies, making applications easier to deploy and run consistently across environments.

### Technologies
- Python 3
- Flask
- Docker
- Git and GitHub
