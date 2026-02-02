\# Canary Deployment with Docker, NGINX \& Prometheus



This project demonstrates a canary deployment strategy using Docker Compose.

NGINX splits traffic between a stable and a canary version of a FastAPI app.

Prometheus monitors failures and supports rollback.



\## Run

docker compose up -d



\## Test

curl http://localhost:8080



\## Rollback

docker compose stop app\_v2



