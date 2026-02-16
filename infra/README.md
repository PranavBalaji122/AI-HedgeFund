# Infra

**To do:** Add infrastructure-as-code and deployment docs here.

- **Optional:** Terraform (or similar) for Snowflake warehouses, databases, roles; or just document manual Snowflake setup and point to `contracts/snowflake` and `scripts/snowflake/create_tables`.
- **Optional:** Docker/K8s manifests for running services in a real environment; or document “run via docker-compose” and point to root `docker-compose.yml`.
- **Secrets:** Document that secrets stay out of the repo; use `.env` locally and a secrets manager (e.g. AWS Secrets Manager, Vault) in production; reference `configs/env.example`.
