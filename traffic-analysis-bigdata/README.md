# 🚦 Système d'Analyse du Trafic — Big Data Pipeline

**Projet ESISA 4ème Année — 2026**  
Technologies : Kafka · Spark Structured Streaming · Spark MLlib · Streamlit · Docker

---

## 📁 Structure du projet

```
PROJECT/
├── docker-compose.yml      ← Kafka + Zookeeper + Spark (démarrage environnement)
├── requirements.txt        ← Dépendances Python
├── kafka_producer.py       ← Phase 2 : Stream le JSON vers Kafka
├── train_model.py          ← Phase 4 : Entraînement MLlib (offline)
├── spark_streaming.py      ← Phase 3 : Pipeline Spark Streaming
├── dashboard.py            ← Phase 5 : Dashboard Streamlit
├── rapport_final.ipynb     ← Rapport technique
└── local_merged_data_01_04.json  ← Dataset (4.5 Go)
```

---

## ⚡ Démarrage rapide (dans l'ordre)

### Étape 1 — Installer les dépendances
```bash
pip install -r requirements.txt
```

### Étape 2 — Démarrer Kafka et Spark
```bash
docker-compose up -d
docker ps    # Vérifier que tous les conteneurs tournent
```

### Étape 3 — Entraîner le modèle ML (une seule fois)
```bash
spark-submit train_model.py
```
→ Sauvegarde le modèle dans `traffic_model/`

### Étape 4 — Démarrer le pipeline Spark Streaming
```bash
spark-submit \
  --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.4.0 \
  spark_streaming.py
```
→ En attente de messages Kafka...

### Étape 5 — Démarrer le producteur Kafka
```bash
python kafka_producer.py
```
→ Stream le JSON vers Kafka (simulateur temps réel)

### Étape 6 — Lancer le dashboard
```bash
streamlit run dashboard.py
```
→ Ouvre http://localhost:8501

---

## 🔧 Prérequis système

- **Python** ≥ 3.9
- **Java** ≥ 11 (requis par Spark)
- **Docker Desktop** (Windows)
- **8 Go RAM minimum** recommandés

---

## 📊 Dataset

| Propriété | Valeur |
|---|---|
| Fichier | `local_merged_data_01_04.json` |
| Taille | 4.5 Go |
| Enregistrements | 5 000 000+ |
| Variable cible | `etat_trafic` (Fluide/Dense/Bloqué/Inconnu) |
| Colonnes clés | `q` (débit), `k` (vitesse), `t_1h` (timestamp) |

---

## 🏗 Architecture

```
local_merged_data_01_04.json
         │
         ▼
  kafka_producer.py  ──►  Kafka Topic "trafic"
                                   │
                                   ▼
                         spark_streaming.py
                         - Parse JSON
                         - Nettoie les données
                         - Fenêtres 10 minutes
                         - Calcul indicateurs
                         - Prédictions MLlib
                         - Génère alertes
                                   │
                     ┌─────────────┤
                     ▼             ▼
               output/         console
           streaming_results   (debug)
                     │
                     ▼
               dashboard.py  →  http://localhost:8501
```
