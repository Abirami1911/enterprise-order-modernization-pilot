# enterprise-order-modernization-pilot

Sample mixed monorepo for testing a Phase 1 DevOps analyzer.

## Structure
- `services/orders_api` - FastAPI backend
- `apps/customer-portal` - React frontend
- `shared/contracts` - shared schemas

## Intent
This repo intentionally does **not** include:
- Dockerfile
- Terraform
- CI/CD workflow

That allows the analyzer to detect missing DevOps assets and recommend/generate a Dockerfile.
