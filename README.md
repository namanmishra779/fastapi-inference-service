# FastAPI Inference Service

A small HTTP inference service: send a number to `/predict` and receive the
model's prediction (`x * 2`). The container uses a pinned Python base image tag
and runtime packages, installs dependencies before copying the application,
runs as a non-root user, and checks `/health`.

## Run locally

From this directory, create a virtual environment and install the development
requirements:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m uvicorn app:app --host 0.0.0.0 --port 8000
```

In another terminal, try the API:

```powershell
curl.exe "http://localhost:8000/predict?x=21"
curl.exe "http://localhost:8000/health"
```

Expected responses:

```json
{"prediction":42.0}
{"status":"ok"}
```

Interactive API documentation is available at <http://localhost:8000/docs>.

## Test

```powershell
.\.venv\Scripts\python.exe -m pytest
```

## Build and run the container

Run these commands from this directory. The server binds to `0.0.0.0` inside
the container so Docker's published port can reach it.

```powershell
docker build -t inference:1.0 .
docker run -d -p 8000:8000 --name inference inference:1.0
curl.exe "http://localhost:8000/predict?x=21"
docker ps
docker exec inference whoami
```

The prediction should be `42.0`, Docker should show the container as healthy
after its first health check, and `whoami` should print `appuser`.

Stop and remove the container when finished:

```powershell
docker rm -f inference
```

## Push the image

Replace `YOUR_DOCKERHUB_USERNAME` with your Docker Hub username. Sign in with
`docker login` first if you have not already.

```powershell
docker tag inference:1.0 YOUR_DOCKERHUB_USERNAME/inference:1.0
docker push YOUR_DOCKERHUB_USERNAME/inference:1.0
```
