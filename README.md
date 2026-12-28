# aws-terraform-docker-app

A small Flask API packaged with Docker and (in the next steps) deployed to AWS with Terraform.

## Project status

- [x] Day 1: Flask API and Dockerfile
- [x] Day 2: docker-compose, PostgreSQL and image optimization
- [x] Day 3+: Terraform (VPC, EC2, ALB, Auto Scaling, RDS) and CI/CD
- [ ] Day 4: EC2 instance running the container
- [ ] Day 5+: ALB, Auto Scaling, RDS and CI/CD

## Endpoints

| Method | Path      | Description                         |
|--------|-----------|-------------------------------------|
| GET    | `/`       | Returns a greeting and app metadata |
| GET    | `/health` | Health check, returns `{"status":"ok"}` |
| GET    | `/db-check` | Connects to PostgreSQL and returns its version |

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
## Run with Docker Compose (app + PostgreSQL)

```bash
cp .env.example .env              # then edit .env and set DB_PASSWORD
docker compose up -d --build
curl http://localhost:5000/health
curl http://localhost:5000/db-check
```

Stop everything (add `-v` to also delete the database volume):

```bash
docker compose down
```

## Configuration

The app is configured with environment variables:

| Variable      | Default | Description              |
|---------------|---------|--------------------------|
| `APP_VERSION` | `1.0.0` | Version shown on `/`     |
| `PORT`        | `5000`  | Port for `python app.py` |
| `DB_HOST`     | unset   | PostgreSQL host          |
| `DB_PORT`     | `5432`  | PostgreSQL port          |
| `DB_NAME`     | unset   | Database name            |
| `DB_USER`     | unset   | Database user            |
| `DB_PASSWORD` | unset   | Database password        |

## Infrastructure (Terraform)

The `terraform/` folder creates the network layer on AWS:

- 1 VPC (`10.0.0.0/16`)
- 2 public subnets and 2 private subnets across 2 Availability Zones
- 1 Internet Gateway, a public route table (`0.0.0.0/0` via IGW) and a private route table

Prerequisites: [Terraform](https://developer.hashicorp.com/terraform/install) >= 1.6 and the
[AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) configured with a profile.

```bash
export AWS_PROFILE=terraform-dev
cd terraform
terraform init
terraform plan
terraform apply
terraform destroy      # remove everything when you are done
```