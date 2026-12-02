"""
TODO: генератор управляемых событий для экспериментов.

Обязательные параметры:
- RATE_PER_SECOND
- DURATION_SECONDS
- EVENT_TIME_DELAY_SECONDS
- DUPLICATE_EVERY_N (или вероятность дубликата)

Для дубликата повторно отправляйте тот же event_id и тот же payload.
"""
import json
import random
import time
import uuid

from kafka import KafkaProducer

TOPIC = "wikipedia-events"
BOOTSTRAP = "localhost:9092"

RATE_PER_SECOND = 10
DURATION_SECONDS = 60
EVENT_TIME_DELAY_SECONDS = 0
DUPLICATE_EVERY_N = 0

CATEGORIES = ["enwiki", "dewiki", "frwiki", "ruwiki"]
EVENT_TYPES = ["edit", "new", "log"]


def create_event(delay_seconds: int = 0) -> dict:
    """TODO: сформируйте событие по контракту README."""
    # event_id создаётся один раз на логическое событие.
    # event_time должен быть старше текущего времени на delay_seconds.
    raise NotImplementedError


def main() -> None:
    """TODO: создайте producer, отправляйте события с заданной частотой."""
    # Подсказка: целевой интервал между событиями = 1 / RATE_PER_SECOND.
    # Не забывайте flush/close и обработку Ctrl+C.
    raise NotImplementedError


if __name__ == "__main__":
    main()
