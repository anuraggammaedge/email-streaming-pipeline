from pyspark.sql.types import StructType, StructField, StringType, LongType

account_schema = StructType(
    [
        StructField("event_type", StringType(), True),
        StructField("user_id", LongType(), True),
        StructField("name", StringType(), True),
        StructField("email", StringType(), True),
    ]
)
