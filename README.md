# Automated CI Pipeline for a Python Flask Application

A beginner-friendly DevOps portfolio starter demonstrating Git, GitHub Actions,
automated tests, and Docker image building.

## What this project currently does

- Runs a small Flask web application.
- Provides `/` and `/health` endpoints.
- Runs automated tests with pytest.
- Uses GitHub Actions to test the app and build a Docker image on pushes/PRs to `main`.

**Important:** This starter performs CI and a Docker build. It does not yet deploy to
AWS or another cloud provider. Add and test a real deployment workflow before
describing it as a completed CD deployment project on your resume.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
python app.py
```

Open http://127.0.0.1:5000 and http://127.0.0.1:5000/health.

## Run tests

```bash
pytest -q
```

## Build and run with Docker

```bash
docker build -t flask-cicd-starter .
docker run --rm -p 5000:5000 flask-cicd-starter
```

## Publish to GitHub

1. Create a new **public** GitHub repository, e.g. `automated-flask-ci-pipeline`.
2. Extract this ZIP and open the extracted folder in a terminal.
3. Run:

```bash
git init
git add .
git commit -m "Add Flask app and CI workflow"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/automated-flask-ci-pipeline.git
git push -u origin main
```

4. Open the repository's **Actions** tab and check that the workflow passes.

## Suggested next improvements

- Add code coverage and linting.
- Publish the Docker image to GitHub Container Registry (GHCR).
- Add a deployment job to a cloud VM or managed container platform.
- Store deployment credentials only in GitHub Actions Secrets; never commit passwords,
  API keys, private keys, or `.env` files.

## Resume wording (only after you have run and understood it)

"Created a Python Flask CI pipeline using GitHub Actions and pytest, with Docker
image build automation."
