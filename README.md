# DevDeploy

DevDeploy is a simple web application built using FastAPI and Docker.

## Features

- Home page (`/`)
- Notes page (`/notes`)
- Health check (`/health`)

## Requirements

- Python
- Docker
- FastAPI
- Uvicorn

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python -m uvicorn app:app --reload
```

Open `http://localhost:8000` in your browser.

## Build Docker Image

```bash
docker build -t devdeploy .
```

## Run Docker Container

```bash
docker run -p 8000:8000 devdeploy
```

Open `http://localhost:8000` in your browser.

## Technologies Used

- Python
- FastAPI
- Docker
- Git and GitHub