
# Assignment Submission Portal

## Project Description
A containerised Assignment Submission Portal
using Python Flask, Docker and Jenkins.

## Requirements
- Python
- Docker Desktop
- Git
- Jenkins

## Dockerfile Method

Build:

docker build -t assignment-portal:v1 .

Run:

docker volume create portal-data

docker run -d --name assignment-portal -p 5000:5000 -v portal-data:/app/data assignment-portal:v1

## Docker Compose Method

Build:

docker compose build

Run:

docker compose up -d

Test:

docker compose run --rm tests

Stop:

docker compose down

## Application URLs

Home:
http://localhost:5000

Submissions:
http://localhost:5000/submissions

## Jenkins
The Jenkins pipeline builds and tests the portal, then deploys it with Docker Compose.
Docker Hub publishing is optional. Enable `PUBLISH_TO_DOCKERHUB` when starting a build
after adding a Jenkins username/password credential with ID `dockerhub-credentials`.
