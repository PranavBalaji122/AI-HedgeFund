# Contracts & Schemas

Shared data contracts and Snowflake table definitions. All services and scripts should align with these schemas.

- **snowflake/** — DDL and table schemas for Snowflake (raw bars, news, latest views, orders, fills).
- **models/** — Pydantic models and API request/response shapes used across services.

Do not put service-specific business logic here; keep this folder as the single source of truth for structure.
