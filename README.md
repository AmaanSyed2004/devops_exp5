# Express (Node) frontend + Flask backend

This repository contains a minimal example project showing how to connect a Node.js + Express frontend to a Flask backend. It includes Dockerfiles for both services and a `docker-compose.yaml` to run them together on a shared network.

Project layout

- `frontend/` - Express app that serves a static HTML form and forwards submissions to the Flask backend.
- `backend/` - Flask app that handles `/submit` POST requests and returns JSON.
- `docker-compose.yaml` - Compose file to build and run both services.

How it works

- The browser loads the form from the Express frontend (port 3000).
- The frontend has a small JS snippet that POSTs the form to `POST /proxy/submit` on the Express app.
- The Express app forwards that JSON payload to the Flask backend at `http://backend:5000/submit` (in Compose) and returns the backend response to the browser.

Local dev (without Docker)

1. Start backend:

   - Create and activate a Python virtualenv, then:

     pip install -r backend/requirements.txt
     python backend/app.py

   The Flask app will listen on port 5000.

2. Start frontend:

   cd frontend
   npm install
   node app.js

   The frontend will listen on port 3000 and proxy requests to `BACKEND_URL` (defaults to http://localhost:5000).

Using Docker Compose

Build and run both services:

```powershell
docker compose up --build
```

This maps host port 3000 → frontend and 5000 → backend. Compose sets `BACKEND_URL=http://backend:5000` for the frontend so the containerized frontend can reach the backend by service name.

Building and pushing images to Docker Hub

I can't push images to Docker Hub from this environment. Below are the commands you can run locally. Replace `<your-dockerhub-username>` with your Docker Hub account.

```powershell
# build and tag images
docker build -t <your-dockerhub-username>/exp-frontend:latest ./frontend
docker build -t <your-dockerhub-username>/exp-backend:latest ./backend

# login and push
docker login
docker push <your-dockerhub-username>/exp-frontend:latest
docker push <your-dockerhub-username>/exp-backend:latest
```

Pushing to GitHub

1. Initialize a git repo and push (one-time):

```powershell
git init
git add .
git commit -m "Add frontend+backend sample with Dockerfiles and compose"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

Notes and next steps

- The Express frontend uses Node 18+ global fetch. If your Node is older, install a fetch polyfill.
- You may want to add TLS, input sanitization, production process manager, and mounting volumes for live reload during development.
