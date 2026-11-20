import json
from confluent_kafka import Consumer
from app.worker.processor import process_transaction
import os

KAFKA_BROKER = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
config = {
        'bootstrap.servers': KAFKA_BROKER,
        'group.id': 'fraud-workers',
        'auto.offset.reset': 'earliest'
    }

def run_worker():

    consumer = Consumer(config)
    consumer.subscribe(['transactions_to_analyze'])

    print("Worker gotowy. Czekam na transakcje...")

    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue

            if msg.error():
                print(f"Wystąpił bład Kafki: {msg.error()}")
                continue  
            
            try:
                transaction = json.loads(msg.value())
                transaction_id = transaction["transaction_id"]

                process_transaction(transaction_id)
            except Exception as e:
                print(f"Error processing message: {e}")
                
                
            
    except KeyboardInterrupt:
        print("Zamykanie Kafki...")
    finally:
        consumer.close()


if __name__ == "__main__":
    run_worker()