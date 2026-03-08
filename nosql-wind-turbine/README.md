# 🌬️ Wind Turbine IoT Monitoring — NoSQL Pipeline

An IoT data pipeline for real-time wind turbine monitoring using **MQTT**, **Redis**, and **MongoDB**. Sensor data flows from turbines through a message broker into a fast cache layer and then into a persistent NoSQL database.

## 📋 Overview

This project simulates a real-world IoT scenario where wind turbines emit sensor readings (e.g., wind speed, rotation, power output). The pipeline:

1. **Receives** sensor data via MQTT protocol
2. **Caches** recent readings in **Redis** for fast access
3. **Persists** data into **MongoDB** for long-term storage and analytics

## 🏗️ Architecture

```
Wind Turbine Sensors
        │
        ▼  (MQTT Protocol)
  MQTT Broker (Mosquitto)
        │
        ▼
mqtt_to_redis.py  ───►  Redis (cache: latest readings)
                                  │
                         redis_to_mongo.py
                                  │
                                  ▼
                            MongoDB (persistent store)
```

## 📁 Project Structure

```
nosql-wind-turbine/
├── mqtt_to_redis.py     # MQTT subscriber → writes to Redis
├── redis_to_mongo.py    # Reads from Redis → writes to MongoDB
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- **Docker** (to run MQTT broker, Redis, MongoDB)
- Python 3.8+

### 1. Start Services (Docker)

```bash
# Start Mosquitto MQTT broker
docker run -d --name mosquitto -p 1883:1883 eclipse-mosquitto

# Start Redis
docker run -d --name redis -p 6379:6379 redis

# Start MongoDB
docker run -d --name mongodb -p 27017:27017 mongo
```

### 2. Install Python Dependencies

```bash
pip install paho-mqtt redis pymongo
```

### 3. Run the Pipeline

```bash
# Terminal 1: Start the MQTT → Redis consumer
python mqtt_to_redis.py

# Terminal 2: Start the Redis → MongoDB sync
python redis_to_mongo.py
```

## ⚙️ Configuration

Edit the connection settings at the top of each script:

| Parameter | Default | Description |
|-----------|---------|-------------|
| `MQTT_BROKER` | `localhost` | MQTT broker host |
| `MQTT_PORT` | `1883` | MQTT broker port |
| `REDIS_HOST` | `localhost` | Redis host |
| `MONGO_URI` | `mongodb://localhost:27017/` | MongoDB connection string |
| `TOPIC` | `wind_turbine/#` | MQTT topic to subscribe to |

## 📊 Data Schema

Each turbine reading contains:

```json
{
  "turbine_id": "T001",
  "timestamp": "2026-01-15T10:30:00Z",
  "wind_speed": 12.5,
  "rotation_rpm": 15.3,
  "power_kw": 2500.0,
  "temperature_c": 45.2,
  "status": "normal"
}
```

## 🔧 Technologies

| Technology | Role |
|-----------|------|
| MQTT (Mosquitto) | IoT messaging protocol |
| Redis | In-memory cache for real-time readings |
| MongoDB | Persistent document store |
| Python `paho-mqtt` | MQTT client library |
| Python `pymongo` | MongoDB driver |

---

*Part of the NoSQL Databases curriculum — ISTA OFPPT*
