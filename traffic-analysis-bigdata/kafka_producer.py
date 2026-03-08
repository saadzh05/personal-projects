"""
kafka_producer.py
-----------------
Lit le fichier local_merged_data_01_04.json et envoie chaque enregistrement
dans le topic Kafka "trafic" à raison de 1 message toutes les 0.1 secondes
pour simuler un flux temps réel.

Prérequis:
    pip install kafka-python ijson
"""

import ijson
import json
import time
from kafka import KafkaProducer

KAFKA_BROKER = "localhost:9092"
TOPIC = "trafic"
JSON_FILE = "local_merged_data_01_04.json"
DELAY = 0.1  # secondes entre chaque message

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BROKER,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

print(f"[Producer] Connexion à Kafka : {KAFKA_BROKER}")
print(f"[Producer] Envoi dans le topic : {TOPIC}")
print(f"[Producer] Lecture du fichier : {JSON_FILE}")

count = 0
errors = 0

with open(JSON_FILE, "rb") as f:
    for record in ijson.items(f, "item"):
        try:
            # Filtrage des champs utiles et conversion des Decimal en float
            msg = {
                "iu_ac":       record.get("iu_ac"),
                "libelle":     record.get("libelle"),
                "etat_trafic": record.get("etat_trafic"),
                "q":           float(record.get("q")) if record.get("q") is not None else None,
                "k":           float(record.get("k")) if record.get("k") is not None else None,
                "t_1h":        record.get("t_1h"),
                "geo_point_2d":record.get("geo_point_2d"),
                "iu_nd_amont": record.get("iu_nd_amont"),
                "iu_nd_aval":  record.get("iu_nd_aval"),
            }
            producer.send(TOPIC, value=msg)
            count += 1
            if count % 500 == 0:
                print(f"[Producer] {count} messages envoyés...")
            time.sleep(DELAY)
        except Exception as e:
            errors += 1
            if errors <= 10:
                print(f"[Producer] Erreur sur un enregistrement : {e}")

producer.flush()
print(f"[Producer] Terminé. {count} messages envoyés, {errors} erreurs.")
