from pyspark.sql import SparkSession
from pyspark.sql.functions import split, col
from pyspark.sql.types import StructType, StructField, StringType, LongType
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

print("=" * 60)
print("SPARK STRUCTURED STREAMING - KAFKA TO HDFS")
print("=" * 60)

# Initialize Spark session
try:
    logger.info("Initializing Spark session...")
    spark = SparkSession.builder \
        .appName("KafkaToHDFS-Ecommerce") \
        .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.1.1") \
        .getOrCreate()
    
    spark.sparkContext.setLogLevel("WARN")
    logger.info("✓ Spark session initialized successfully")
except Exception as e:
    logger.error(f"✗ Error initializing Spark: {e}")
    raise

# Configuration
KAFKA_BROKER = "ecommerce-kafka:9092"
KAFKA_TOPIC = "ecommerce-events"
HDFS_OUTPUT_PATH = "hdfs://ecommerce-namenode:9000/user/spark/ecommerce_events"
HDFS_CHECKPOINT_PATH = "hdfs://ecommerce-namenode:9000/user/spark/checkpoints/kafka_to_hdfs"

print(f"Kafka Broker: {KAFKA_BROKER}")
print(f"Kafka Topic: {KAFKA_TOPIC}")
print(f"HDFS Output: {HDFS_OUTPUT_PATH}")
print(f"Checkpoint: {HDFS_CHECKPOINT_PATH}")
print("=" * 60)

# Define schema for CSV data
# CSV format: timestamp,visitorid,event,itemid,transactionid
schema = StructType([
    StructField("timestamp", LongType(), True),
    StructField("visitorid", LongType(), True),
    StructField("event", StringType(), True),
    StructField("itemid", LongType(), True),
    StructField("transactionid", LongType(), True)
])

try:
    # Read from Kafka
    logger.info("Connecting to Kafka stream...")
    df = spark.readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", KAFKA_BROKER) \
        .option("subscribe", KAFKA_TOPIC) \
        .option("startingOffsets", "latest") \
        .option("failOnDataLoss", "false") \
        .load()
    
    logger.info("✓ Connected to Kafka stream")
    
    # Parse CSV data from Kafka
    # Kafka sends the value as bytes, we need to:
    # 1. Cast to string
    # 2. Split by comma
    # 3. Map to schema fields
    logger.info("Parsing CSV data...")
    
    df_parsed = df.select(
        col("value").cast("string").alias("csv_line")
    ).select(
        split(col("csv_line"), ",").alias("fields")
    ).select(
        col("fields")[0].cast(LongType()).alias("timestamp"),
        col("fields")[1].cast(LongType()).alias("visitorid"),
        col("fields")[2].cast(StringType()).alias("event"),
        col("fields")[3].cast(LongType()).alias("itemid"),
        col("fields")[4].cast(LongType()).alias("transactionid")
    )
    
    logger.info("✓ CSV parsing configured")
    
    # Write stream to HDFS in Parquet format
    logger.info("Starting stream to HDFS...")
    
    query = df_parsed.writeStream \
        .format("parquet") \
        .option("path", HDFS_OUTPUT_PATH) \
        .option("checkpointLocation", HDFS_CHECKPOINT_PATH) \
        .outputMode("append") \
        .trigger(processingTime="10 seconds") \
        .start()
    
    logger.info("✓ Stream started successfully")
    print("\n" + "=" * 60)
    print("✓ STREAMING IN PROGRESS")
    print("  Press Ctrl+C to stop")
    print("=" * 60 + "\n")
    
    # Wait for termination
    query.awaitTermination()
    
except KeyboardInterrupt:
    logger.info("\n✗ Stream interrupted by user")
    query.stop()
    spark.stop()
except Exception as e:
    logger.error(f"✗ Error during streaming: {e}")
    raise
finally:
    logger.info("✓ Spark session closed")
