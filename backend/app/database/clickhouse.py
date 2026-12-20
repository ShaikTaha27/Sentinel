import os
import clickhouse_connect

client = clickhouse_connect.get_client(
    host=os.getenv("CLICKHOUSE_HOST", "clickhouse"),
    port=int(os.getenv("CLICKHOUSE_PORT", "8123")),
    username=os.environ["CLICKHOUSE_USER"],
    password=os.environ["CLICKHOUSE_PASSWORD"],
    database=os.environ["CLICKHOUSE_DATABASE"],
    autogenerate_session_id=False
)


def initialize_clickhouse():
    client.command("""
        CREATE TABLE IF NOT EXISTS logs (
            project_id UInt64,
            timestamp DateTime64(3, 'UTC'),
            level LowCardinality(String),
            message String,
            service_name LowCardinality(String),
            attributes String,
            ingested_at DateTime64(3, 'UTC') DEFAULT now64(3)
        )
        ENGINE = MergeTree()
        PARTITION BY toYYYYMM(timestamp)
        ORDER BY (project_id, timestamp)
    """)

    client.command("""
        CREATE TABLE IF NOT EXISTS metrics (
            project_id UInt64,
            timestamp DateTime64(3, 'UTC'),
            name LowCardinality(String),
            value Float64,
            unit LowCardinality(String),
            service_name LowCardinality(String),
            attributes String,
            ingested_at DateTime64(3, 'UTC') DEFAULT now64(3)
        )
        ENGINE = MergeTree()
        PARTITION BY toYYYYMM(timestamp)
        ORDER BY (project_id, name, timestamp)
    """)

    client.command("""
        CREATE TABLE IF NOT EXISTS traces (
            project_id UInt64,
            trace_id String,
            span_id String,
            parent_span_id Nullable(String),
            name LowCardinality(String),
            service_name LowCardinality(String),
            start_time DateTime64(3, 'UTC'),
            end_time DateTime64(3, 'UTC'),
            duration_ms Float64,
            status LowCardinality(String),
            attributes String,
            ingested_at DateTime64(3, 'UTC') DEFAULT now64(3)
        )
        ENGINE = MergeTree()
        PARTITION BY toYYYYMM(start_time)
        ORDER BY (project_id, trace_id, start_time)
    """)