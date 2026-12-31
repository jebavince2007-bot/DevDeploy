![DevDeploy CI](https://github.com/jebavince2007-bot/DevDeploy/actions/workflows/ci.yml/badge.svg)

# DevDeploy: Automated Multi-Stage Docker & CI/CD Pipeline Hub

## Project Description

DevDeploy is a Python Flask application that demonstrates Docker containerization, PostgreSQL database integration, automated testing, and Continuous Integration using GitHub Actions.

## Technologies Used

- Python
- Flask
- PostgreSQL
- Docker
- Docker Compose
- Pytest
- Flake8
- GitHub Actions

## Features

- Home page API
- Health check API
- Create and view notes
- PostgreSQL database storage
- Docker containerization
- Multi-stage Docker build
- Automated testing and code linting
- GitHub Actions CI pipeline

## Project Structure

```text
DevDeploy/
├── .github/
│   └── workflows/
│       └── ci.yml
├── tests/
│   └── test_app.py
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-dev.txt
├── .env.example
├── .dockerignore
├── .gitignore
└── README.md
