from confluent_kafka import Producer
from app.schemas.transaction import TransactionDetailsResponse
import os

KAFKA_BROKER = os.getenv("KAFKA_BOOTSTRAP_SERVERS",'localhost:9092')

producer = Producer({
    'bootstrap.servers': KAFKA_BROKER
})

def send_transaction_event(transaction_data: TransactionDetailsResponse):
    json_transaction_data = transaction_data.model_dump_json()
    producer.produce(
        topic="transactions_to_analyze",
        value=json_transaction_data
        )
    producer.flush()
