![DevDeploy CI](https://github.com/jebavince2007-bot/DevDeploy/actions/workflows/ci.yml/badge.svg)

# DevDeploy: Automated Multi-Stage Docker & CI/CD Pipeline Hub

## 1. Project Description

DevDeploy is a Python Flask application that demonstrates Docker containerization, PostgreSQL database integration, automated testing, and Continuous Integration and Continuous Deployment (CI/CD) using GitHub Actions.

The project demonstrates how to develop, test, containerize, deploy, and monitor a web application using DevOps tools.

## 2. Technologies Used

- Python 3.12
- Flask
- PostgreSQL
- Neon PostgreSQL
- Docker
- Docker Compose
- Gunicorn
- Pytest
- Flake8
- Git
- GitHub
- GitHub Actions
- Render

## 3. Features

- Home page API
- Database health check API
- Create new notes
- View saved notes
- PostgreSQL database integration
- Local PostgreSQL using Docker Compose
- Cloud PostgreSQL using Neon
- Docker containerization
- Multi-stage Docker build
- Production server using Gunicorn
- Request logging with response time
- Automated testing using Pytest
- Code quality checking using Flake8
- Automated CI pipeline using GitHub Actions
- Automatic deployment to Render after successful CI
- Live web application hosting

## 4. Project Structure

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
```

## 5. Requirements

- Python 3.12
- Docker Desktop
- Git
- GitHub account
- Neon account
- Render account

## 6. How to Run the Project Locally

### Step 1: Clone the Repository

```bash
git clone https://github.com/jebavince2007-bot/DevDeploy.git
```

### Step 2: Open the Project Folder

```bash
cd DevDeploy
```

### Step 3: Create the Environment File

```powershell
Copy-Item .env.example .env
```

### Step 4: Start the Application

```bash
docker compose up -d --build
```

### Step 5: Check Running Containers

```bash
docker compose ps
```

### Step 6: Open the Application

```text
http://localhost:8000
```

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Displays welcome message |
| GET | /health | Checks database health |
| GET | /notes | Displays all saved notes |
| POST | /notes | Creates a new note |

### Example: Create a Note

**POST request URL:**

```text
http://localhost:8000/notes
```

**JSON request body:**

```json
{
  "title": "My First Note"
}
```

**Successful response:** HTTP status code 201.

**Empty title response:** HTTP status code 400.

## 8. Automated Testing

The project uses Pytest for automated testing.

**Run the tests:**

```bash
python -m pytest -v
```

**Current test cases:**

1. Health endpoint test.
2. Home endpoint test.
3. Empty note validation test.
4. Successful note creation test.

All four test cases pass.

## 9. Code Quality Checking

The project uses Flake8 to check Python code quality.

**Run:**

```bash
python -m flake8 app.py tests
```

Flake8 checks the Python source code for style and formatting issues.

## 10. Docker Commands

**Start the application:**

```bash
docker compose up -d --build
```

**Check running containers:**

```bash
docker compose ps
```

**View application logs:**

```bash
docker compose logs app
```

**Stop the containers:**

```bash
docker compose down
```

## 11. Multi-Stage Docker Build

The project uses a multi-stage Dockerfile.

### Builder Stage

- Uses Python 3.12 slim image.
- Installs application dependencies.
- Prepares dependencies for the final image.

### Final Stage

- Uses Python 3.12 slim image.
- Copies installed application dependencies.
- Copies application files.
- Creates the notes table.
- Starts the application using Gunicorn.

## 12. Production Server Using Gunicorn

The application uses Gunicorn as its production WSGI server.

Features:

- Runs the Flask application using Gunicorn.
- Supports multiple request-handling threads.
- Uses the port provided by the hosting platform.
- Replaces Flask's built-in development server.

## 13. Database Integration Using Neon

Neon provides the cloud PostgreSQL database for the deployed application.

Features:

- Cloud-hosted PostgreSQL database.
- Secure database connection using the DATABASE_URL environment variable.
- Connection pooling.
- Automatic creation of the notes table.
- Database health checking.

The application uses local PostgreSQL when running with Docker Compose and Neon PostgreSQL when deployed on Render.

The database password is stored as an environment variable and is not included in the source code.

## 14. Application Logging

The application includes request logging to monitor its activity.

Each request records:

- HTTP request method.
- Request path.
- HTTP response status code.
- Response time in milliseconds.

Logs can be viewed using:

```bash
docker compose logs app
```

Render also provides application logs through its dashboard.

## 15. CI/CD Pipeline Using GitHub Actions

GitHub Actions automatically executes the workflow when code is pushed or a pull request is created.

### CI Pipeline Steps

1. Checkout repository.
2. Set up Python.
3. Install application dependencies.
4. Install development dependencies.
5. Run Flake8.
6. Run Pytest.
7. Build Docker image.

If linting, testing, or Docker building fails, the build job reports a failure.

### Automated Deployment

After the build job succeeds, GitHub Actions triggers Render deployment.

The deployment process works as follows:

1. Developer pushes code to the main branch.
2. GitHub Actions starts the CI workflow.
3. Flake8 checks code quality.
4. Pytest executes automated tests.
5. Docker image is built.
6. If all CI checks pass, GitHub Actions uses the Render Deploy Hook.
7. Render deploys the latest successfully tested commit.
8. The updated application becomes available online.

Deployment is restricted to successful pushes to the main branch. Pull requests run CI checks without triggering deployment.

The Render Deploy Hook is stored securely in GitHub Repository Secrets using the name `RENDER_DEPLOY_HOOK`.

### CI/CD Pipeline Diagram

```text
Developer Push
      |
      v
  GitHub Main
      |
      v
 GitHub Actions
      |
      v
   Run Flake8
      |
      v
  Run Pytest
      |
      v
 Docker Build
      |
      v
  CI Successful?
      |
      v
 Trigger Render Deploy Hook
      |
      v
  Render Deployment
      |
      v
 Live DevDeploy Application
```

## 16. Cloud Deployment Using Render

The application is deployed using Render Web Services.

**Live Application URL:**

https://devdeploy-app.onrender.com

**Deployment features:**

- Docker-based deployment.
- Production server using Gunicorn.
- Cloud PostgreSQL connection using Neon.
- Environment-based configuration.
- Health check endpoint.
- Application request logging.
- Automatic deployment after successful GitHub Actions CI.

### Health Check

```text
https://devdeploy-app.onrender.com/health
```

Expected response:

```json
{
  "status": "ok"
}
```

## 17. GitHub Repository

**Repository URL:**

https://github.com/jebavince2007-bot/DevDeploy

## 18. Conclusion

DevDeploy demonstrates an automated DevOps workflow using Python Flask, PostgreSQL, Neon, Docker, Docker Compose, Gunicorn, Pytest, Flake8, GitHub Actions, and Render.

The project demonstrates application development, database integration, containerization, automated testing, production server configuration, cloud deployment, request logging, and Continuous Integration and Continuous Deployment.

It provides an example of how a web application can be developed, tested, containerized, and automatically deployed using modern DevOps tools.