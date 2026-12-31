
![DevDeploy CI](https://github.com/jebavince2007-bot/DevDeploy/actions/workflows/ci.yml/badge.svg)

# DevDeploy: Automated Multi-Stage Docker & CI/CD Pipeline Hub

## 1. Project Description

DevDeploy is a Python Flask application that demonstrates Docker containerization, PostgreSQL database integration, automated testing, and Continuous Integration using GitHub Actions.

The project demonstrates how to develop, test, containerize, and automate a web application using DevOps tools.

## 2. Technologies Used

- Python
- Flask
- PostgreSQL
- Docker
- Docker Compose
- Pytest
- Flake8
- Git
- GitHub Actions

## 3. Features

- Home page API
- Health check API
- Create new notes
- View saved notes
- PostgreSQL database integration
- Persistent database storage
- Docker containerization
- Multi-stage Docker build
- Automated testing using Pytest
- Code quality checking using Flake8
- Automated CI pipeline using GitHub Actions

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

- Python
- Docker Desktop
- Git
- GitHub account

## 6. How to Run the Project

### Step 1: Clone the Repository

```powershell
git clone https://github.com/jebavince2007-bot/DevDeploy.git
```

### Step 2: Open the Project Folder

```powershell
cd DevDeploy
```

### Step 3: Create the Environment File

```powershell
Copy-Item .env.example .env
```

### Step 4: Start the Application

```powershell
docker compose up -d --build
```

### Step 5: Check Running Containers

```powershell
docker compose ps
```

### Step 6: Open the Application

http://localhost:8000

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Displays welcome message |
| GET | /health | Checks application health |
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

**Successful response:** HTTP status code: 201

**Empty title response:** HTTP status code: 400

## 8. Automated Testing

The project uses Pytest for automated testing.

**Run the tests:**

```powershell
python -m pytest -v
```

**Current test cases:**

1. Health endpoint test.
2. Home endpoint test.
3. Empty note validation test.

## 9. Code Quality Checking

The project uses Flake8 to check Python code quality.

**Run:**

```powershell
python -m flake8 app.py tests
```

## 10. Docker Commands

**Start the application:**

```powershell
docker compose up -d --build
```

**Check running containers:**

```powershell
docker compose ps
```

**View application logs:**

```powershell
docker compose logs app
```

**Stop the containers:**

```powershell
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
- Starts the Flask application.

## 12. CI/CD Pipeline Using GitHub Actions

GitHub Actions automatically executes the CI workflow when code is pushed to the main branch or when a pull request is created.

### CI Pipeline Steps

1. Checkout repository.
2. Set up Python.
3. Install application dependencies.
4. Install development dependencies.
5. Run Flake8.
6. Run Pytest.
7. Build Docker image.

If linting or testing fails, the workflow reports a failure.

The CI badge at the top displays the workflow status.

## 13. GitHub Repository

**Repository URL:**

https://github.com/jebavince2007-bot/DevDeploy

## 14. Conclusion

DevDeploy demonstrates a basic DevOps workflow using Python Flask, PostgreSQL, Docker, Docker Compose, Pytest, Flake8, and GitHub Actions.

The project demonstrates application development, database integration, containerization, automated testing, and Continuous Integration.
