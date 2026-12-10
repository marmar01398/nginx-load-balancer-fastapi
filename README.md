\# Nginx Reverse Proxy and Load Balancing with FastAPI



DevOps project 2026-2027: Nginx Open Source as a reverse proxy and load balancer in front of 3 FastAPI instances, run with Docker Compose.



\## Architecture

Client -> Nginx (port 80) -> fastapi1, fastapi2, fastapi3 (port 8000)



\## Run

docker compose up -d --build



\## Test

\- http://localhost/ and http://localhost/docs

\- Load balancing: run 9 requests and check that `served\_by` changes

\- Failover: `docker compose stop fastapi2`, then send requests

\- Config check: `docker compose exec nginx nginx -t`



\## Files

\- app/main.py: FastAPI application (returns the container hostname in `served\_by`)

\- Dockerfile: builds the FastAPI image

\- nginx/nginx.conf: reverse proxy and upstream (load balancing) configuration

\- docker-compose.yml: 3 FastAPI services + Nginx

