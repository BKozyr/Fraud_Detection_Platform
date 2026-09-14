from app.services.fraud_service import analyze_transaction
from app.schemas.transaction import TransactionStatus
from app.models.transaction import Transaction 

def test_analyze_transaction_safe(transaction):
    
    result = analyze_transaction(transaction)
    
    assert result.status == TransactionStatus.SAFE

def test_analyze_transaction_fraud(transaction):
    transaction.transaction_amount = 50000.00 
    
    result = analyze_transaction(transaction)
    
    assert result.status == TransactionStatus.SUSPICIOUS