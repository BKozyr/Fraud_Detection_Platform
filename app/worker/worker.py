from datetime import datetime
import json

from confluent_kafka import Consumer
from app.db.database import SessionLocal
from app.models.fraud_result import FraudResult
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionStatus

config = {
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'fraud-workers',
    'auto.offset.reset': 'earliest'
}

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

        if msg:
            with SessionLocal() as db:
                transaction = json.loads(msg.value().decode('utf-8'))
                print(transaction)
                #sztuczna analiza
                
                transaction_id = transaction["transaction_id"]
                fraud_result = FraudResult(
                                    transaction_id = transaction_id,
                                    risk_score= 0,
                                    status= TransactionStatus.SAFE,
                                    analyzed_at= datetime.now(),
                                    )
                #update statusu
                tx = db.query(Transaction).filter(Transaction.transaction_id == transaction_id).first()

                if tx is None:
                    print("Tranzakcja o podanym ID nie istnieje")
                    continue

                tx.status = fraud_result.status
                
                db.add(fraud_result)
                db.commit()

except KeyboardInterrupt:
    print("Zamykanie Kafki...")
finally:
    consumer.close()