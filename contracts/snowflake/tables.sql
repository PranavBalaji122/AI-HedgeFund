-- Snowflake table definitions. Run in order or via scripts/snowflake/create_tables.sql
-- Person B owns: bars_1m, news_raw, latest_bars, latest_news
-- Person A / trading_loop owns: orders, fills, portfolio_snapshots, features, predictions

-- ========== Raw data (Person B: ingestion) ==========
CREATE TABLE IF NOT EXISTS bars_1m (
    symbol          VARCHAR(20) NOT NULL,
    ts_utc          TIMESTAMP_NTZ NOT NULL,
    open            NUMBER(20, 6) NOT NULL,
    high            NUMBER(20, 6) NOT NULL,
    low             NUMBER(20, 6) NOT NULL,
    close           NUMBER(20, 6) NOT NULL,
    volume          NUMBER(20, 0) NOT NULL,
    source          VARCHAR(50) DEFAULT 'ingestion',
    ingested_at_utc TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP(),
    PRIMARY KEY (symbol, ts_utc)
);

CREATE TABLE IF NOT EXISTS news_raw (
    id              VARCHAR(100) NOT NULL,
    published_at_utc TIMESTAMP_NTZ NOT NULL,
    title           VARCHAR(1000),
    body            VARCHAR(100000),
    source          VARCHAR(100),
    symbols         ARRAY,
    ingested_at_utc TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP(),
    PRIMARY KEY (id)
);

-- ========== Latest views (Person B: normalization / views) ==========
CREATE OR REPLACE VIEW latest_bars AS
SELECT * FROM bars_1m
QUALIFY ROW_NUMBER() OVER (PARTITION BY symbol ORDER BY ts_utc DESC) = 1;

CREATE OR REPLACE VIEW latest_news AS
SELECT * FROM news_raw
QUALIFY ROW_NUMBER() OVER (ORDER BY published_at_utc DESC) <= 10000;

-- ========== Trading (Person A: trading_loop) ==========
CREATE TABLE IF NOT EXISTS orders (
    order_id        VARCHAR(64) NOT NULL,
    symbol          VARCHAR(20) NOT NULL,
    side            VARCHAR(4) NOT NULL,   -- BUY | SELL
    quantity        NUMBER(20, 4) NOT NULL,
    order_type      VARCHAR(20) DEFAULT 'LIMIT',
    limit_price     NUMBER(20, 6),
    ts_utc          TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP(),
    status          VARCHAR(20) DEFAULT 'PENDING',
    PRIMARY KEY (order_id)
);

CREATE TABLE IF NOT EXISTS fills (
    fill_id         VARCHAR(64) NOT NULL,
    order_id        VARCHAR(64) NOT NULL,
    symbol          VARCHAR(20) NOT NULL,
    side            VARCHAR(4) NOT NULL,
    quantity        NUMBER(20, 4) NOT NULL,
    price           NUMBER(20, 6) NOT NULL,
    ts_utc          TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP(),
    PRIMARY KEY (fill_id)
);

CREATE TABLE IF NOT EXISTS portfolio_snapshots (
    snapshot_id     VARCHAR(64) NOT NULL,
    ts_utc          TIMESTAMP_NTZ NOT NULL,
    positions       VARIANT,   -- JSON: { symbol: { qty, avg_price } }
    cash            NUMBER(20, 6),
    PRIMARY KEY (snapshot_id)
);

-- ========== Features / predictions (Person A: features + modeling) ==========
CREATE TABLE IF NOT EXISTS features (
    symbol          VARCHAR(20) NOT NULL,
    ts_utc          TIMESTAMP_NTZ NOT NULL,
    feature_set     VARIANT,
    created_at_utc  TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP(),
    PRIMARY KEY (symbol, ts_utc)
);

CREATE TABLE IF NOT EXISTS predictions (
    prediction_id   VARCHAR(64) NOT NULL,
    symbol          VARCHAR(20) NOT NULL,
    ts_utc          TIMESTAMP_NTZ NOT NULL,
    signal          NUMBER(10, 6),   -- e.g. return forecast
    model_version   VARCHAR(50),
    created_at_utc  TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP(),
    PRIMARY KEY (prediction_id)
);
