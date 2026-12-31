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

## How to Run the Project

### Requirements

- Python
- Docker Desktop
- Git

### Steps

1. Clone the repository:

       git clone https://github.com/jebavince2007-bot/DevDeploy.git

2. Open the project folder:

       cd DevDeploy

3. Create the environment file:

       Copy-Item .env.example .env

4. Start the application:

       docker compose up -d --build

5. Check the running containers:

       docker compose ps

6. Open the application:

       http://localhost:8000

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /health | Health status |
| GET | /notes | View all notes |
| POST | /notes | Create a note |

### Create a Note

Send a POST request to:

    http://localhost:8000/notes

JSON request body:

    {
      "title": "My First Note"
    }

A successful request returns HTTP status code 201.

An empty title returns HTTP status code 400.

## Automated Testing

Run tests using:

    python -m pytest -v

The current test suite checks:

- Health endpoint
- Home endpoint
- Empty note validation

## Code Quality Checking

Run Flake8:

    python -m flake8 app.py tests

## Docker Commands

Start containers:

    docker compose up -d --build

Check containers:

    docker compose ps

Stop containers:

    docker compose down

View application logs:

    docker compose logs app

## CI/CD Pipeline

GitHub Actions automatically runs the CI workflow when code is pushed to the main branch or when a pull request is created.

The workflow performs these steps:

1. Checkout the repository.
2. Set up Python.
3. Install application dependencies.
4. Install development dependencies.
5. Run Flake8.
6. Run Pytest.
7. Build the Docker image.

If a test or code quality check fails, the workflow reports a failure.

## Multi-Stage Docker Build

The project uses a multi-stage Dockerfile.

- Builder Stage: Installs application dependencies.
- Final Stage: Copies the required dependencies and application files into the final image.

## GitHub Repository

https://github.com/jebavince2007-bot/DevDeploy

## Conclusion

DevDeploy demonstrates a basic DevOps workflow using Flask, PostgreSQL, Docker, automated testing, code quality checking, and GitHub Actions.
