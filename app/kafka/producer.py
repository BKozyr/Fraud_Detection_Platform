from confluent_kafka import Producer
from app.schemas.transaction import TransactionDetailsResponse
producer = Producer({
    'bootstrap.servers': 'localhost:9092'
})

def send_transaction_event(transaction_data: TransactionDetailsResponse):
    json_transaction_data = transaction_data.model_dump_json()
    producer.produce(
        topic="transactions_to_analyze",
        value=json_transaction_data
        )
    producer.flush()
