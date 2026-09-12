import json
from confluent_kafka import Consumer
from app.db.database import SessionLocal
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionStatus
from app.services.fraud_service import analyze_transaction
import os

KAFKA_BROKER = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")

config = {
    'bootstrap.servers': KAFKA_BROKER,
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
                #zmiana statusu
                transaction_id = transaction["transaction_id"]
                print(f"Nowa Tranzakcja, id transakcji: {transaction_id}")
                tx = db.query(Transaction).filter(Transaction.transaction_id == transaction_id).first()
                
                if tx is None:
                    print("Tranzakcja o podanym ID nie istnieje")
                    continue
                
                tx.status = TransactionStatus.PROCESSING

                db.commit()
                print(f"Procesuje tranzakcje {transaction_id}")
                #analiza
                try:
                    fraud_result = analyze_transaction(tx)
                    tx.status = fraud_result.status
                    
                    db.add(fraud_result)
                    db.commit()

                    print(f"Tranzakcja przeanalizowana, status {fraud_result.status}")
                except Exception as e:
                    print(f"Błąd  podczas analizy transakcji: {e}")
                    tx.status = TransactionStatus.FAILED
                    db.commit()
        
except KeyboardInterrupt:
    print("Zamykanie Kafki...")
finally:
    consumer.close()