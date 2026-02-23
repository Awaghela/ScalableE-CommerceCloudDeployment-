# Scalable E-Commerce Cloud Deployment (Flask + Docker + Terraform + Jenkins)

This repository is a **reference implementation** of a production-style e-commerce backend:
- **Flask REST APIs** (Products, Orders, Health)
- **PostgreSQL** (local via Docker Compose; cloud via **AWS RDS** using Terraform)
- **S3** for object storage (e.g., product images)
- **Docker** for packaging
- **Terraform** for repeatable AWS provisioning (VPC, EC2 ASG, ALB, RDS, S3, IAM)
- **Jenkins** pipeline template for CI/CD

> Note: The Terraform in this repo is a practical template to get you started. You should review security, networking,
> and scaling defaults for your environment and organizational standards before production use.

---

## 1) Local Run (fastest)

### Prereqs
- Docker + Docker Compose

### Run
```bash
cd backend
docker compose up --build
```

### Test
```bash
curl http://localhost:8080/health
curl http://localhost:8080/api/products
```

---

## 2) API Endpoints

Base URL (local): `http://localhost:8080`

- `GET /health` -> liveness
- `GET /api/products` -> list products
- `POST /api/products` -> create product
- `GET /api/products/<id>` -> get product
- `PUT /api/products/<id>` -> update product
- `DELETE /api/products/<id>` -> delete product

- `GET /api/orders` -> list orders
- `POST /api/orders` -> create order (with line items)
- `GET /api/orders/<id>` -> get order

---

## 3) Environment Variables

Backend (`backend/.env` or runtime env):
- `DATABASE_URL` (e.g., `postgresql://postgres:postgres@db:5432/ecommerce`)
- `AWS_REGION`
- `S3_BUCKET` (optional for upload endpoint stubs)
- `JWT_SECRET` (optional if you add auth)

---

## 4) Terraform (AWS)

### Prereqs
- Terraform >= 1.5
- AWS CLI configured (`aws configure`) or IAM role on CI
- An AWS account with permissions

### Deploy (high-level)
```bash
cd infra/terraform
terraform init
terraform plan -var="project_name=ecommerce-demo" -var="db_password=CHANGE_ME"
terraform apply -var="project_name=ecommerce-demo" -var="db_password=CHANGE_ME"
```

Outputs include:
- ALB DNS name (public entrypoint)
- RDS endpoint
- S3 bucket name

### Destroy
```bash
terraform destroy -var="project_name=ecommerce-demo" -var="db_password=CHANGE_ME"
```

---

## 5) Jenkins

A sample `Jenkinsfile` is included. Typical flow:
1. Lint + unit tests
2. Build Docker image
3. Push to registry (ECR) (placeholders provided)
4. Deploy / rolling update (placeholder script provided)

---

## 6) Project Structure
```
backend/              Flask service + DB models + Docker
infra/terraform/      AWS infra templates (VPC, ALB, ASG, RDS, S3, IAM)
scripts/              helper scripts (build, deploy stubs)
Jenkinsfile           CI/CD pipeline example
```

---

## 7) Notes / Extending
- Add auth (JWT/OAuth), rate limiting, request validation
- Add caching (Redis/ElastiCache)
- Add async workers (Celery/SQS) for long tasks (emails, image processing)
- Add observability (structured logs, tracing)

