
from app.db.database import SessionLocal
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionStatus
from app.services.fraud_service import analyze_transaction


def process_transaction(transaction_id: int) -> None:
    with SessionLocal() as db:

        print(f"Nowa transakcja, ID: {transaction_id}")

        # 1. Pobranie transakcji
        transaction = db.query(Transaction).filter(
            Transaction.transaction_id == transaction_id
        ).first()

        if transaction is None:
            raise LookupError(
                f"Transaction with ID {transaction_id} not found"
            )

        # 2. Zmiana statusu na PROCESSING
        transaction.status = TransactionStatus.PROCESSING
        db.commit()
        db.refresh(transaction)

        # 3. Analiza transakcji
        try:
            fraud_result = analyze_transaction(transaction)

        except Exception as e:
            print(f"Błąd podczas analizy transakcji: {e}")

            db.rollback()
            db.refresh(transaction)

            transaction.status = TransactionStatus.FAILED
            db.commit()
            return

        # 4. Zapis wyniku i końcowego statusu
        # 4. Zapis wyniku i końcowego statusu
        try:
            transaction.status = fraud_result.status
            db.add(fraud_result)
            db.commit()

        except Exception:
            db.rollback()
            raise

        print(
            f"Transakcja przeanalizowana, status: {fraud_result.status}"
        )
