# DevDeploy: Automated Multi-Stage Docker & CI/CD Pipeline Hub

## Project Description
DevDeploy is a simple Python Flask web application packaged using Docker.

## Technologies Used
- Python
- Flask
- Docker
- Git and GitHub

## Application Routes
- `/` - Displays a welcome message.
- `/notes` - Displays a list of notes.
- `/health` - Checks application health.

## Requirements
- Python 3
- Docker Desktop
- Git

## Run Locally
```bash
python -m pip install -r requirements.txt
python app.py
```

Open: http://localhost:8000

## Build Docker Image
```bash
docker build -t devdeploy .
```

## Run Docker Container
```bash
docker run -d --name devdeploy-app -p 8000:8000 devdeploy
```

## View Docker Logs
```bash
docker logs devdeploy-app
```

## Stop Docker Container
```bash
docker stop devdeploy-app
```

## GitHub Repository
https://github.com/jebavince2007-bot/DevDeploy