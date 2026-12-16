# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A small Flask app (a learning project for AWS / DevOps) that serves one welcome page, deployed as a Docker container that runs Gunicorn, with a Jenkins pipeline. There are no tests and no linter configured.

## Commands

```bash
# Local dev server (Flask debug mode, port 5000)
venv/bin/python main.py

# Run with Gunicorn as in production (port 8000)
venv/bin/gunicorn --bind 0.0.0.0:8000 main:app

# Docker: build the image and run the container (app at http://localhost:8000)
docker build -t aws-learning .
docker rm -f aws-learning || true
docker run -d --name aws-learning -p 8000:8000 aws-learning

# Quick check without a server
venv/bin/python -c "from main import app; print(app.test_client().get('/').status_code)"
```

## Architecture

- `main.py` holds the whole app. The page content (the `TOPICS` and `STEPS` lists) is defined as Python data in `main.py` and passed into `templates/welcome.html`, which loops over it with Jinja. To change what the page shows, edit those lists, not the HTML.
- The routes `/`, `/dashboard` and `/home` all render the same template with the same context.
- `templates/welcome.html` loads its styles from `static/style.css` through `url_for('static', ...)`.
- Gunicorn loads the app as `main:app`, so the module name and the `app` variable must stay as they are.
- Port 5000 is used only by `main.py`'s dev server. Gunicorn, the Dockerfile and the Jenkins deploy all use port **8000**. Jenkins itself runs on port 8080.

## CI/CD (Jenkinsfile)

- On `main`, the pipeline builds the `aws-learning` image, then replaces the running `aws-learning` container (`docker rm -f` then `docker run`) on the Jenkins host.
- It is triggered by a GitHub push webhook (`githubPush()`) sent to `<jenkins-url>/github-webhook/`. Locally, Jenkins is exposed to GitHub through ngrok.
- The `when { branch 'main' }` checks only work in a **Multibranch Pipeline** job. A plain Pipeline job doesn't have branch information, and a Freestyle job ignores the `Jenkinsfile` completely.
- Jenkins needs access to the host's Docker daemon to run the `docker` commands.

## Conventions

- Keep things simple. The repo owner prefers minimal, beginner-readable files (for example the short `Dockerfile`) over production hardening.
- `.dockerignore` excludes `venv/`, `.env`, `.idea` and `.git` from the image.
