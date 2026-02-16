# Architecture

**To do:** Add an architecture diagram here.

Suggested contents:

- **Diagram:** Data sources → Ingestion (Person B) → Snowflake (bars_1m, news_raw, latest_bars, latest_news). Snowflake → Features service (NLP + feature builder) and Modeling service (training + inference). Trading loop (Person A): every 1 min — get predictions → policy gate → portfolio/risk → OMS → send orders to Sim exchange; receive fills → update portfolio → log orders/fills/snapshots to Snowflake. Daily rebalance.
- **Components:** Ingestion, Features, Modeling, Trading loop, Sim exchange, Shared lib, Contracts/schemas.
- **Data flow:** 1-min bars and news in; features and predictions out; orders to sim exchange; fills and portfolio state back to Snowflake.

Use Mermaid (e.g. in GitHub) or export an image and link it.
