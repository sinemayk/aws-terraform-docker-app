# aws-terraform-docker-app

A small Flask API packaged with Docker and (in the next steps) deployed to AWS with Terraform.

## Project status

- [x] Day 1: Flask API and Dockerfile
- [x] Day 2: docker-compose, PostgreSQL and image optimization
- [x] Day 3: Terraform VPC, subnets, internet gateway and route tables
- [x] Day 4: EC2 instance running the container (Docker Hub image, SSM access)
- [x] Day 5: Application Load Balancer and Auto Scaling group
- [x] Day 6: Terraform modules (vpc, alb, compute) and S3 remote state
- [ ] Day 7+: RDS, code quality and CI/CD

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
- An Application Load Balancer (HTTP :80) across both public subnets with a `/health` target group check
- A launch template and an Auto Scaling group (2-4 Amazon Linux 2023 instances, target tracking on CPU) that install Docker and run the app container
- Security groups: internet -> ALB -> instances (HTTP only, no SSH) and an IAM role for SSM Session Manager access

Prerequisites: [Terraform](https://developer.hashicorp.com/terraform/install) >= 1.6 and the
[AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) configured with a profile.

```bash
export AWS_PROFILE=terraform-dev
cd terraform
cp terraform.tfvars.example terraform.tfvars   # set docker_image
cp backend.hcl.example backend.hcl             # set your state bucket name
terraform init -backend-config=backend.hcl
terraform plan
terraform apply
terraform output app_url
terraform destroy      # remove everything when you are done
```

### Terraform layout

```
terraform/
├── main.tf            # calls the modules
├── variables.tf, outputs.tf, providers.tf, backend.tf
├── backend.hcl.example
└── modules/
    ├── vpc/           # VPC, subnets, internet gateway, route tables
    ├── alb/           # load balancer, target group, listener, ALB security group
    └── compute/       # launch template, Auto Scaling group, instance security group, IAM
```

### Remote state

Terraform state is stored in a private, versioned S3 bucket with native state locking
(`use_lockfile`, Terraform >= 1.10). The bucket is created once, outside Terraform:

```bash
aws s3api create-bucket --bucket <your-bucket> --region us-east-1
aws s3api put-bucket-versioning --bucket <your-bucket> --versioning-configuration Status=Enabled
aws s3api put-public-access-block --bucket <your-bucket> \
  --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
```
