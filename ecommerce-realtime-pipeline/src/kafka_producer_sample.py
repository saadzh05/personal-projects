from kafka import KafkaProducer
from kafka.errors import KafkaError
import time
import csv
import os
import sys

# Configuration
KAFKA_BROKER = 'localhost:9093'  # Updated port
TOPIC = 'ecommerce-events'

# Get the project root directory
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(project_root, 'data')
csv_file = os.path.join(data_dir, 'events_sample.csv')

print("=" * 60)
print("KAFKA PRODUCER - SAMPLE EVENTS STREAMING")
print("=" * 60)
print(f"Kafka Broker: {KAFKA_BROKER}")
print(f"Topic: {TOPIC}")
print(f"Data File: {os.path.basename(csv_file)}")
print("=" * 60)

# Check if file exists
if not os.path.exists(csv_file):
    print(f"\n✗ Error: File not found - {csv_file}")
    print(f"  Please ensure events_sample.csv is in: {data_dir}")
    sys.exit(1)

# Initialize Kafka producer
try:
    print("\n[1/3] Connecting to Kafka broker...")
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BROKER,
        api_version=(0, 10, 1),
        retries=5
    )
    print("✓ Connected to Kafka successfully")
except KafkaError as e:
    print(f"✗ Error connecting to Kafka: {e}")
    print("\nTroubleshooting:")
    print("  1. Ensure Docker containers are running: docker-compose ps")
    print("  2. Check Kafka logs: docker logs kafka")
    print(f"  3. Verify Kafka is accessible at {KAFKA_BROKER}")
    sys.exit(1)

# Stream events
try:
    print(f"\n[2/3] Streaming sample events...")
    
    with open(csv_file, 'r', encoding='UTF-8') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)  # Skip header
        
        event_count = 0
        start_time = time.time()
        
        for row in reader:
            line = ','.join(row)  # Convert row back to CSV line
            producer.send(TOPIC, line.encode('utf-8'))
            event_count += 1
            
            # Small delay to simulate streaming
            time.sleep(0.005)
            
            # Print progress every 100 lines
            if event_count % 100 == 0:
                print(f"  Streamed {event_count:,} events...")
        
        # Flush remaining messages
        producer.flush()
        
        elapsed = time.time() - start_time
        avg_rate = event_count / elapsed if elapsed > 0 else 0
        
        print(f"\n[3/3] Streaming complete!")
        print("=" * 60)
        print(f"✓ Total events streamed: {event_count:,}")
        print(f"✓ Time elapsed: {elapsed:.2f} seconds")
        print(f"✓ Average rate: {avg_rate:.0f} events/sec")
        print("=" * 60)
        
except FileNotFoundError as e:
    print(f"✗ Error: File not found - {e}")
    sys.exit(1)
except KeyboardInterrupt:
    print("\n\n✗ Streaming interrupted by user")
    producer.flush()
    producer.close()
    sys.exit(0)
except Exception as e:
    print(f"✗ Error during streaming: {e}")
    sys.exit(1)
finally:
    producer.close()
    print("\n✓ Kafka producer closed")
