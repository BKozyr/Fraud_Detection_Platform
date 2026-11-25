
import json
from unittest.mock import Mock, call

import pytest

from app.worker import worker


def make_message(payload):

    msg = Mock()
    msg.error.return_value = None
    msg.value.return_value = json.dumps(payload).encode("utf-8")

    return msg


def test_process_message_commits_after_processing(monkeypatch):

    consumer = Mock()
    consumer.commit.return_value = []

    msg = make_message({"transaction_id": 123})

    process_mock = Mock()

    # Rejestrujemy kolejność wywołań obu operacji
    events = Mock()
    events.attach_mock(process_mock, "process_transaction")
    events.attach_mock(consumer.commit, "commit")

    monkeypatch.setattr(
        worker,
        "process_transaction",
        process_mock
    )

    worker.process_message(consumer, msg)

    assert events.mock_calls == [
        call.process_transaction(123),
        call.commit(message=msg, asynchronous=False)
    ]


def test_process_message_does_not_commit_on_processing_error(
    monkeypatch
):

    consumer = Mock()

    msg = make_message({"transaction_id": 123})

    process_mock = Mock(
        side_effect=RuntimeError("Database unavailable")
    )

    monkeypatch.setattr(
        worker,
        "process_transaction",
        process_mock
    )

    with pytest.raises(RuntimeError, match="Database unavailable"):
        worker.process_message(consumer, msg)

    process_mock.assert_called_once_with(123)
    consumer.commit.assert_not_called()


def test_process_message_invalid_json():

    consumer = Mock()

    msg = Mock()
    msg.error.return_value = None
    msg.value.return_value = b"invalid json"

    with pytest.raises(json.JSONDecodeError):
        worker.process_message(consumer, msg)

    consumer.commit.assert_not_called()


def test_process_message_offset_commit_error(monkeypatch):

    consumer = Mock()
    consumer.commit.return_value = None

    msg = make_message({"transaction_id": 123})

    process_mock = Mock()

    monkeypatch.setattr(
        worker,
        "process_transaction",
        process_mock
    )

    with pytest.raises(RuntimeError, match="Kafka offset commit failed"):
        worker.process_message(consumer, msg)

    process_mock.assert_called_once_with(123)
    consumer.commit.assert_called_once_with(
        message=msg,
        asynchronous=False
    )
