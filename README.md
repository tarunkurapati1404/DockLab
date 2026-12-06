# DockLab 🐳

A Docker deep-dive project: one tool, covered end to end, plus a small AI helper.
Built with Python (Flask) on WSL2, everything else is plain Docker.

## What this project covers

| Area | What's in here |
|------|----------------|
| Dockerfile | Multi-stage build, non-root user, HEALTHCHECK |
| Layers & cache | Ordered COPY for fast rebuilds, tags v1→v4 |
| Volumes | Named volume keeps /visits alive across container deletes |
| Networks | User-defined network, containers reach each other by name, isolation |
| Compose | Multi-service setup, depends_on with health condition |
| Registry | Image published on GHCR |
| AI | docklab-doctor: paste a Docker error, get a plain-English fix |

## Run the app

docker build -t docklab:v4 .
docker run -d -p 5000:5000 -v docklab-data:/data --name docklab docklab:v4
curl http://localhost:5000/visits   # keeps counting across restarts

Or the one-file way:

docker compose up -d

Pull the published image:

docker pull ghcr.io/tarunkurapati1404/docklab:v4

## docklab-doctor 🩺

A tiny CLI that explains Docker errors with the OpenAI API.

1. Copy .env.example to .env and add your OPENAI_API_KEY
2. Run it:

python doctor.py "your docker error here"

Or in a container:

docker build -f Dockerfile.doctor -t docklab-doctor:latest .
docker run --rm -it --env-file .env docklab-doctor "your docker error here"

## Layout

app.py / Dockerfile / docker-compose.yml → the app
doctor.py / Dockerfile.doctor → the AI helper