from datetime import datetime, timezone
import json
from unittest.mock import patch
from app.kafka.producer import send_transaction_event


@patch("app.kafka.producer.producer")
def test_send_transaction_event_calls_producer(mock_producer, dummy_transaction):

    send_transaction_event(dummy_transaction)

    assert mock_producer.produce.called is True

@patch("app.kafka.producer.producer")
def test_send_transaction_event_topic(mock_producer, dummy_transaction):
    send_transaction_event(dummy_transaction)
    #args, kwargs
    _ ,kwargs = mock_producer.produce.call_args

    assert kwargs["topic"] == "transactions_to_analyze"

@patch("app.kafka.producer.producer")
def test_send_transaction_event_serializes_payload(mock_producer, dummy_transaction):
    send_transaction_event(dummy_transaction)

    _, kwargs = mock_producer.produce.call_args
    transaction_data = kwargs["value"]
    paylaod = json.loads(transaction_data)

    assert paylaod["transaction_id"] == 999
    assert paylaod["transaction_amount"] == "150.5"
    assert paylaod["transaction_date"] == "2026-08-11T15:30:00Z"
    assert paylaod["status"] == "queued"

@patch("app.kafka.producer.producer")
def test_send_transaction_event_flush(mock_producer, dummy_transaction):

    send_transaction_event(dummy_transaction)
    mock_producer.flush.assert_called_once()