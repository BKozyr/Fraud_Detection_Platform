from confluent_kafka import Producer
from app.schemas.transaction import TransactionDetailsResponse
import os
from app.core.config import get_settings

settings = get_settings()

producer = Producer({
    "bootstrap.servers": settings.kafka_bootstrap_servers
})

def send_transaction_event(transaction_data: TransactionDetailsResponse):
    delivery_error = None

    def delivery_report(err, msg):
        nonlocal delivery_error

        if err is not None:
            delivery_error = err

    json_transaction_data = transaction_data.model_dump_json()
    producer.produce(
        topic="transactions_to_analyze",
        value=json_transaction_data,
        on_delivery=delivery_report
        )

    remaining = producer.flush(timeout=10)

    if remaining > 0:
        raise TimeoutError(
            "Kafka message delivery timed out"
        )

    if delivery_error is not None:
        raise RuntimeError(
            f"Kafka delivery failed: {delivery_error}"
        )
