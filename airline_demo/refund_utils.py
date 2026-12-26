"""Refund parsing and validation. Used by bronze, silver, gold, and verification."""

import json

from pyspark.sql import functions as F
from pyspark.sql.window import Window

refund_schema = """
    schema_version INT,
    source_system STRING,
    event_id STRING,
    entity_type STRING,
    entity_id STRING,
    entity_version INT,
    effective_at STRING,
    emitted_at STRING,
    payload STRUCT<
        refund_id: STRING,
        payment_id: STRING,
        booking_segment_id: STRING,
        disruption_id: STRING,
        amount: STRING,
        currency: STRING,
        status: STRING
    >
"""

KEY_COLS = ["source_system", "refund_id", "entity_version"]
STATE_COLS = ["status", "amount", "currency"]


def raw_refunds(spark, events):
    """Store refund JSON with the same schema the refund parser reads."""
    return spark.createDataFrame(
        [(json.dumps(e),) for e in events], "raw_event STRING"
    )


def parse_events(raw_events):
    return (
        raw_events
        .select(F.from_json("raw_event", refund_schema).alias("e"))
        .select("e.*")
        .withColumn("refund_id", F.col("payload.refund_id"))
        .withColumn("status", F.col("payload.status"))
        .withColumn("amount", F.col("payload.amount").cast("decimal(18,2)"))
        .withColumn("currency", F.col("payload.currency"))
        .dropDuplicates([*KEY_COLS, "event_id", *STATE_COLS])
    )


def find_version_conflicts(df):
    return (
        df.select(*KEY_COLS, *STATE_COLS)
        .distinct()
        .groupBy(*KEY_COLS)
        .count()
        .filter("count > 1")
    )


def find_event_id_conflicts(df):
    return (
        df
        .groupBy("source_system", "event_id")
        .count()
        .where(F.col("count") > 1)
    )


def assert_no_conflicts(df):
    if find_version_conflicts(df).limit(1).count() > 0:
        raise ValueError("Refund version conflict")
    elif find_event_id_conflicts(df).limit(1).count() > 0:
        raise ValueError("Refund event id conflict")


def latest_versions(df):
    df = df.dropDuplicates(["source_system", "event_id"])
    w = (
        Window.partitionBy("source_system", "refund_id")
        .orderBy(F.col("entity_version").desc())
    )
    return df.withColumn("rn", F.row_number().over(w)).where("rn = 1")


def sum_completed(latest):
    zero = F.lit(0).cast("decimal(18,2)")
    return (
        latest.where("status = 'COMPLETED'")
        .agg(F.coalesce(F.sum("amount"), zero).alias("total_refunded"))
    )
