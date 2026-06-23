import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json, current_timestamp, struct, to_json, lit, when
from app.schemas.account_schema import account_schema

spark = (
    SparkSession.builder.appName("AccountEventPipeline")
    .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.1")
    .getOrCreate()
)

# Spark receives Kafka records.
# Spark Structured Streaming consumer for Kafka
df = (
    spark.readStream.format("kafka")
    .option("kafka.bootstrap.servers", os.getenv("KAFKA_BOOTSTRAP_SERVERS"))
    .option("subscribe", "user-events")
    .option("startingOffsets", "latest")
    .option("failOnDataLoss", "false")
    .load()
)   # returns binary data in "value" column

# It convets kafka binary value into string
events_df = df.selectExpr("CAST(value AS STRING)")


#string to json 
parsed_df = events_df.select(
    from_json(col("value"), account_schema).alias("data")
).select("data.*")


valid_df = (
    parsed_df
    .filter(col("user_id").isNotNull())
    .filter(col("email").isNotNull())
    )

enriched_df = valid_df.withColumn("processed_at", current_timestamp())


# Store the enriched data into parquet files
storage_query = (
    enriched_df.writeStream   # Continuously write incoming records.
    .format("parquet")      # store data as a parquet file
    .option(                    # location to store the parquet files
        "path",
        "/app/data/account_events"
    )
    .option(                    # Checkpoint stores metadata. Last processed offset, schema, etc. It is used to recover the stream in case of failure.
        "checkpointLocation",
        "/app/checkpoints/account_events"
    )
    .outputMode("append")   # Only add new records. 
    .start()  #  without start -  Spark only creates a plan not execute it. start() - Spark starts executing the plan and returns a StreamingQuery object.
)


# we did'nt need all column to generate email. 
email_df = enriched_df.select(
    col("email"),
    lit("WELCOME").alias("template"),   #lit - creates a constant value for every row.
    col("name"),
    col("event_type")
)


# spark struct df to json string
kafka_email_df = email_df.select(
    to_json(
        struct("*")  # struct("*") creates one object containing all columns.
    ).alias("value") # Kafka sink expects a column named "value" with string data type.
)

email_query = (
    kafka_email_df.writeStream
    .format("kafka")
    .option(
        "kafka.bootstrap.servers",
        os.environ["KAFKA_BOOTSTRAP_SERVERS"]
    )
    .option(
        "topic",        # Write all email events to topic email-events
        "email-events"
    )
    .option(
        "checkpointLocation",
        "/app/checkpoints/email_events"
    )
    .outputMode("append") 
    .start()
)

invalid_df = (
    parsed_df
    .filter(
        col("user_id").isNull()
        | col("email").isNull()
    )
    .withColumn(
        "error_reason",
        when(
            col("user_id").isNull(),
            "user_id_missing"       #add the error reason column to understand why the record is invalid. It is helpful for debugging and monitoring.
        )
        .when(
            col("email").isNull(),
            "email_missing"
        )
    )
)

dlq_df = invalid_df.select(
    to_json(struct("*")).alias("value")
)

dlq_query = (
    dlq_df.writeStream
    .format("kafka")
    .option(
        "kafka.bootstrap.servers",
        os.getenv("KAFKA_BOOTSTRAP_SERVERS")
    )
    .option(
        "topic",
        "dead-letter-events"
    )
    .option(
        "checkpointLocation",
        "/app/checkpoints/dlq_events"
    )
    .outputMode("append")
    .start()
)


spark.streams.awaitAnyTermination()
