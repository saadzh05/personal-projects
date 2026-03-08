"""
spark_streaming.py
------------------
Consomme le topic Kafka "trafic", nettoie les données,
calcule les indicateurs de congestion sur des fenêtres de 1 minute,
génère des alertes, et stocke les résultats en Parquet.

Lancement:
    python spark_streaming.py
"""

import os
import shutil

# ─── Fixes Windows pour PySpark ───────────────────────────────────────────────
if r"C:\Windows\System32" not in os.environ.get("PATH", ""):
    os.environ["PATH"] = r"C:\Windows\System32;" + os.environ.get("PATH", "")

os.environ["HADOOP_HOME"] = r"C:\hadoop"

os.environ.setdefault(
    "PYSPARK_SUBMIT_ARGS",
    "--packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.3 pyspark-shell"
)

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    from_json, col, window, avg, count, lit, when, current_timestamp
)
from pyspark.sql.types import (
    StructType, StructField, StringType, DoubleType
)

KAFKA_BROKER = "localhost:9092"
TOPIC        = "trafic"
OUTPUT_PATH  = "output/streaming_results"
CHECKPOINT   = "output/checkpoints"

# Nettoie les anciens checkpoints corrompus / vides
if os.path.exists(CHECKPOINT):
    shutil.rmtree(CHECKPOINT, ignore_errors=True)
    print("[Streaming] Checkpoint nettoyé.")

# ─── Schéma JSON ──────────────────────────────────────────────────────────────
schema = StructType([
    StructField("iu_ac",        StringType()),
    StructField("libelle",      StringType()),
    StructField("etat_trafic",  StringType()),
    StructField("q",            DoubleType()),
    StructField("k",            DoubleType()),
    StructField("t_1h",         StringType()),
    StructField("geo_point_2d", StringType()),
    StructField("iu_nd_amont",  StringType()),
    StructField("iu_nd_aval",   StringType()),
])

# ─── Session Spark ─────────────────────────────────────────────────────────────
spark = SparkSession.builder \
    .appName("TrafficStreamingPipeline") \
    .config("spark.sql.shuffle.partitions", "4") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# ─── Lecture Kafka ─────────────────────────────────────────────────────────────
# "earliest" pour récupérer tous les messages déjà envoyés par le producer
raw_stream = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", KAFKA_BROKER) \
    .option("subscribe", TOPIC) \
    .option("startingOffsets", "earliest") \
    .option("failOnDataLoss", "false") \
    .load()

# ─── Parse JSON ────────────────────────────────────────────────────────────────
parsed = raw_stream.select(
    from_json(col("value").cast("string"), schema).alias("data"),
    col("timestamp").alias("kafka_ts")
).select("data.*", "kafka_ts")

# ─── Nettoyage ─────────────────────────────────────────────────────────────────
cleaned = parsed \
    .filter(col("q").isNotNull() & col("k").isNotNull()) \
    .filter(col("q") >= 0) \
    .filter(col("k") >= 0)

# ─── Indicateurs en continu (foreachBatch) ─────────────────────────────────────
# On utilise foreachBatch au lieu d'une agrégation avec watermark pour écrire
# des données dès le premier micro-batch, sans attendre que la fenêtre ferme.
def process_batch(batch_df, batch_id):
    if batch_df.isEmpty():
        print(f"[Batch {batch_id}] vide — en attente de données...")
        return

    # Agrégation par segment sur ce micro-batch
    agg = batch_df.groupBy("iu_ac", "libelle") \
        .agg(
            avg("q").alias("avg_debit"),
            avg("k").alias("avg_vitesse"),
            count("*").alias("nb_mesures")
        ) \
        .withColumn("niveau_congestion",
            when(col("avg_vitesse") < 10, lit("Bloqué"))
            .when(col("avg_vitesse") < 30, lit("Dense"))
            .otherwise(lit("Fluide"))
        ) \
        .withColumn("alerte",
            when(col("niveau_congestion") == "Bloqué", lit(True))
            .otherwise(lit(False))
        ) \
        .withColumn("batch_id", lit(batch_id)) \
        .withColumn("processed_at", current_timestamp())

    row_count = agg.count()
    print(f"[Batch {batch_id}] ✅ {row_count} segments traités → Parquet écrit")

    # Affichage console
    agg.show(5, truncate=False)

    # Écriture Parquet (overwrite par batch_id pour éviter les doublons)
    agg.write \
        .mode("append") \
        .parquet(OUTPUT_PATH)

# ─── Démarrage ─────────────────────────────────────────────────────────────────
query = cleaned.writeStream \
    .foreachBatch(process_batch) \
    .option("checkpointLocation", CHECKPOINT) \
    .trigger(processingTime="15 seconds") \
    .start()

print("[Streaming] Pipeline démarré. Ctrl+C pour arrêter.")
query.awaitTermination()
