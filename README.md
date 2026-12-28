# aws-terraform-docker-app

A small Flask API packaged with Docker and (in the next steps) deployed to AWS with Terraform.

## Project status

- [x] Day 1: Flask API and Dockerfile
- [ ] Day 2: docker-compose and image optimization
- [ ] Day 3+: Terraform (VPC, EC2, ALB, Auto Scaling, RDS) and CI/CD

## Endpoints

| Method | Path      | Description                         |
|--------|-----------|-------------------------------------|
| GET    | `/`       | Returns a greeting and app metadata |
| GET    | `/health` | Health check, returns `{"status":"ok"}` |

## Run locally (without Docker)

```bash
cd app
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000

## Run with Docker

```bash
cd app
docker build -t aws-terraform-docker-app:1.0.0 .
docker run -d --name flask-app -p 5000:5000 aws-terraform-docker-app:1.0.0
curl http://localhost:5000/health
```

Stop and remove the container:

```bash
docker stop flask-app && docker rm flask-app
```