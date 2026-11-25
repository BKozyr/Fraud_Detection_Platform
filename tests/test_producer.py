
import json
from unittest.mock import Mock, patch

import pytest

from app.core.config import get_settings
from app.kafka.producer import send_transaction_event


def simulate_successful_delivery(mock_producer):
    """
    Symuluje poprawne dostarczenie wiadomości przez Kafkę.
    """

    def fake_flush(timeout):
        callback = mock_producer.produce.call_args.kwargs["on_delivery"]

        # Kafka informuje: dostarczenie zakończone sukcesem
        callback(None, Mock())

        return 0

    mock_producer.flush.side_effect = fake_flush


@patch("app.kafka.producer.producer")
def test_send_transaction_event_calls_producer(
    mock_producer, dummy_transaction
):
    simulate_successful_delivery(mock_producer)

    send_transaction_event(dummy_transaction)

    mock_producer.produce.assert_called_once()


@patch("app.kafka.producer.producer")
def test_send_transaction_event_topic(
    mock_producer, dummy_transaction
):
    simulate_successful_delivery(mock_producer)

    send_transaction_event(dummy_transaction)

    _, kwargs = mock_producer.produce.call_args

    assert kwargs["topic"] == get_settings().kafka_topic


@patch("app.kafka.producer.producer")
def test_send_transaction_event_serializes_payload(
    mock_producer, dummy_transaction
):
    simulate_successful_delivery(mock_producer)

    send_transaction_event(dummy_transaction)

    _, kwargs = mock_producer.produce.call_args

    payload = json.loads(kwargs["value"])

    assert payload["transaction_id"] == 999
    assert payload["transaction_amount"] == "150.5"
    assert payload["transaction_date"] == "2026-08-11T15:30:00Z"
    assert payload["status"] == "queued"


@patch("app.kafka.producer.producer")
def test_send_transaction_event_flush(
    mock_producer, dummy_transaction
):
    simulate_successful_delivery(mock_producer)

    send_transaction_event(dummy_transaction)

    mock_producer.flush.assert_called_once_with(timeout=10)


@patch("app.kafka.producer.producer")
def test_send_transaction_event_delivery_error(
    mock_producer, dummy_transaction
):
    def fake_flush(timeout):
        callback = mock_producer.produce.call_args.kwargs["on_delivery"]

        # Symulujemy błąd dostarczenia
        callback(RuntimeError("Broker unavailable"), None)

        return 0

    mock_producer.flush.side_effect = fake_flush

    with pytest.raises(RuntimeError, match="Kafka delivery failed"):
        send_transaction_event(dummy_transaction)


@patch("app.kafka.producer.producer")
def test_send_transaction_event_timeout(
    mock_producer, dummy_transaction
):
    mock_producer.flush.return_value = 1

    with pytest.raises(TimeoutError, match="timed out"):
        send_transaction_event(dummy_transaction)
