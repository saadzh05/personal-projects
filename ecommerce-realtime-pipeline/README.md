# E-commerce Real-Time Streaming Analytics

A big data pipeline for processing and analyzing e-commerce events in real-time using Apache Kafka, Apache Spark, and HDFS.

## 📋 Table of Contents
- [Overview](#overview)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)

## 🎯 Overview

This project implements a real-time data pipeline for analyzing e-commerce user behavior using the RetailRocket dataset. It streams events through Kafka, processes them with Spark Structured Streaming, and stores results in HDFS for further analysis.

**Key Features:**
- Real-time event streaming with Apache Kafka
- Distributed processing with Apache Spark (Master + Worker)
- Persistent storage with HDFS
- Comprehensive data analysis and visualization
- Dockerized infrastructure for easy deployment

## 🏗️ Architecture

```
┌─────────────┐      ┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│   CSV Data  │ ───▶ │    Kafka    │ ───▶ │    Spark    │ ───▶ │    HDFS     │
│   Producer  │      │   (9093)    │      │  Streaming  │      │   (9001)    │
└─────────────┘      └─────────────┘      └─────────────┘      └─────────────┘
                            │                     │
                            │                     │
                     ┌──────▼──────┐       ┌──────▼──────┐
                     │  Zookeeper  │       │Spark Worker │
                     │   (2182)    │       │             │
                     └─────────────┘       └─────────────┘
```

## ✅ Prerequisites

- **Docker Desktop** (with WSL2 backend for Windows)
- **Python 3.13.9** or compatible version
- **Java 17** (for local Spark development)
- **Git** (optional, for version control)
- **Minimum 8GB RAM** recommended

## 🚀 Installation

### 1. Clone or Download the Project

```bash
cd c:\Users\saad\Desktop\ecommerce_project
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Verify Docker Installation

```bash
docker --version
docker-compose --version
```

## 📖 Usage

### Step 1: Start the Big Data Infrastructure

Navigate to the config directory and start all services:

```bash
cd config
docker-compose up -d
```

**Verify services are running:**
- Spark Master UI: http://localhost:8082
- Spark Worker UI: http://localhost:8081
- HDFS NameNode UI: http://localhost:9871

### Step 2: Create Kafka Topic (if not auto-created)

```bash
docker exec -it ecommerce-kafka kafka-topics --create --topic ecommerce-events --bootstrap-server localhost:9093 --partitions 1 --replication-factor 1
```

### Step 3: Stream Data to Kafka

From the project root directory:

```bash
python src/kafka_producer.py
```

This will stream events from `data/events.csv` to Kafka topic `ecommerce-events`.

### Step 4: Run Spark Streaming Job

From the project root directory, submit the Spark job (it's automatically mounted inside the container):

```bash
docker exec -it ecommerce-spark-master /spark/bin/spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.1.1 --master spark://ecommerce-spark-master:7077 /app/src/spark_streaming_hdfs.py
```

### Step 5: Run Data Analysis

After collecting enough data in HDFS, run the analysis script:

```bash
python src/main.py
```

Results will be saved in the `results/` directory.

### Step 6: Stop Services

```bash
cd config
docker-compose down
```

To remove all data volumes:

```bash
docker-compose down -v
```

## 📁 Project Structure

```
ecommerce_project/
│
├── src/                          # Source code
│   ├── main.py                   # Data analysis and visualization
│   ├── kafka_producer.py         # Kafka event producer
│   └── spark_streaming_hdfs.py   # Spark streaming job
│
├── data/                         # Data files
│   ├── events.csv                # Main events dataset (92MB)
│   ├── events_sample.csv         # Sample for testing
│   ├── category_tree.csv         # Category hierarchy
│   ├── item_properties_part1.csv # Item properties
│   ├── item_properties_part2.csv # Item properties (cont.)
│   └── jars/                     # Spark Kafka connector JARs
│
├── config/                       # Configuration files
│   └── docker-compose.yml        # Docker services configuration
│
├── results/                      # Analysis outputs
│   ├── user_funnel.csv           # User funnel metrics
│   ├── item_stats.csv            # Item performance stats
│   ├── category_stats.csv        # Category analysis
│   └── item_features.csv         # Item feature matrix
│
├── notebooks/                    # Jupyter notebooks (optional)
├── images/                       # Documentation images
├── docs/                         # Additional documentation
│
├── .gitignore                    # Git ignore rules
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## ⚙️ Configuration

### Port Mappings

| Service       | Internal Port | External Port |
|---------------|---------------|---------------|
| Zookeeper     | 2181          | 2182          |
| Kafka         | 9092          | 9093          |
| HDFS NameNode | 9000          | 9001          |
| HDFS Web UI   | 9870          | 9871          |
| Spark Master  | 8080          | 8082          |
| Spark Master  | 7077          | 7078          |

### Environment Variables

You can customize the following in `config/docker-compose.yml`:

- **KAFKA_BROKER**: Kafka bootstrap servers
- **CLUSTER_NAME**: HDFS cluster name
- **SPARK_WORKER_CORES**: Number of cores per worker
- **SPARK_WORKER_MEMORY**: Memory allocation per worker

## 🔧 Troubleshooting

### Issue: Port Already in Use

**Solution:** Check if ports are available:
```bash
netstat -ano | findstr "9093"
netstat -ano | findstr "2182"
```

Kill the process or change ports in `docker-compose.yml`.

### Issue: Kafka Connection Refused

**Solution:** Ensure Kafka is running and accessible:
```bash
docker logs ecommerce-kafka
```

Check that the broker address in scripts matches: `localhost:9093`

### Issue: Spark Job Fails with Java Version Error

**Solution:** The project is configured for Java 17. Verify your Java version:
```bash
java -version
```

If using WSL2, ensure Java 17 is installed and set as default.

### Issue: HDFS Permission Denied

**Solution:** Create HDFS directories with proper permissions:
```bash
docker exec -it ecommerce-namenode hdfs dfs -mkdir -p /user/spark
docker exec -it ecommerce-namenode hdfs dfs -chmod 777 /user/spark
```

### Issue: Python Import Errors

**Solution:** Reinstall dependencies:
```bash
pip install -r requirements.txt --force-reinstall
```

### Issue: Docker Containers Not Starting

**Solution:** Check Docker logs:
```bash
docker-compose logs
```

Ensure Docker Desktop has enough resources allocated (Settings → Resources).

## 📊 Dataset Information

**Source:** RetailRocket Recommender System Dataset (Kaggle)

**Files:**
- `events.csv`: User interaction events (view, addtocart, transaction)
- `category_tree.csv`: Product category hierarchy
- `item_properties_part1.csv` & `part2.csv`: Item metadata

**Size:** ~92MB total

## 🤝 Contributing

Feel free to submit issues or pull requests for improvements.

## 📝 License

This project is for educational purposes.

## 👤 Author

Saad - E-commerce Analytics Project

---

**Last Updated:** January 2026
