
import json

from confluent_kafka import Consumer, KafkaException

from app.core.config import get_settings
from app.worker.processor import process_transaction


settings = get_settings()

consumer_config = {
    "bootstrap.servers": settings.kafka_bootstrap_servers,
    "group.id": settings.kafka_consumer_group,
    "auto.offset.reset": settings.kafka_auto_offset_reset,
    "enable.auto.commit": False,
    "enable.auto.offset.store": False,
}


def process_message(consumer, msg):

    if msg.error():
        raise KafkaException(msg.error())

    # Odczyt wiadomości
    transaction = json.loads(msg.value())

    transaction_id = transaction["transaction_id"]

    # Przetwarzanie transakcji
    process_transaction(transaction_id)

    # Potwierdzenie wiadomości Kafce
    committed_offsets = consumer.commit(
        message=msg,
        asynchronous=False
    )

    if committed_offsets is None:
        raise RuntimeError("Kafka offset commit failed")

    for partition in committed_offsets:
        if partition.error is not None:
            raise KafkaException(partition.error)


def run_worker():

    consumer = Consumer(consumer_config)
    consumer.subscribe([settings.kafka_topic])

    print("Worker gotowy. Czekam na transakcje...")

    try:
        while True:

            msg = consumer.poll(1.0)

            if msg is None:
                continue

            process_message(consumer, msg)

            print("Wiadomość przetworzona i potwierdzona.")

    except KeyboardInterrupt:
        print("Zamykanie Workera...")

    except Exception:
        print("Błąd przetwarzania. Worker zostanie zatrzymany.")
        raise

    finally:
        consumer.close()


if __name__ == "__main__":
    run_worker()
