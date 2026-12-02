"""
TODO: Реализуйте SSE -> нормализация JSON -> Kafka Producer.

Запускать из корня проекта:
    python src/wikimedia_producer.py

Не вставляйте сюда готовые секреты. Wikimedia EventStreams — публичный источник,
но соблюдайте актуальные правила сервиса и используйте информативный User-Agent.
"""
import json
import time

import requests
import sseclient
from kafka import KafkaProducer

STREAM_URL = "https://stream.wikimedia.org/v2/stream/recentchange"
KAFKA_BOOTSTRAP = "localhost:9092"
TOPIC = "wikipedia-events"


def normalize_event(raw: dict, received_at_ms: int) -> dict:
    """TODO: преобразуйте исходное событие в согласованную схему из README."""
    # Подсказка: исходный timestamp Wikimedia обычно задан в Unix seconds.
    # Не путайте event time и время получения события.
    raise NotImplementedError


def create_producer() -> KafkaProducer:
    """TODO: создайте Producer с JSON value_serializer и подходящими acks/retries."""
    raise NotImplementedError


def run() -> None:
    producer = create_producer()

    # TODO:
    # 1. Откройте requests.get(..., stream=True, timeout=(connect, read)).
    # 2. Проверьте HTTP-статус.
    # 3. Создайте SSEClient.
    # 4. Обрабатывайте только сообщения с полезной нагрузкой.
    # 5. Разберите JSON и вызовите normalize_event.
    # 6. Отправьте событие в TOPIC; используйте event_id как key.
    # 7. Обработайте разрыв соединения с ограниченной задержкой повторного подключения.
    # 8. Закройте producer в finally (flush/close).
    raise NotImplementedError


if __name__ == "__main__":
    run()
