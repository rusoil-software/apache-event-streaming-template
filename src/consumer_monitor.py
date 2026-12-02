"""
TODO: реализуйте измерительный Kafka Consumer.

Измеряйте:
- полученное количество сообщений;
- throughput за фиксированный интервал;
- задержку доставки от received_at до времени получения;
- среднюю/медианную/максимальную задержку.

Важно: received_at — отметка, сделанная Producer. Разница с временем Consumer
не является чистой Flink processing latency.
"""
import json
import time

from kafka import KafkaConsumer

TOPIC = "wikipedia-events"
BOOTSTRAP = "localhost:9092"
GROUP_ID = "lab4-monitor"


def main() -> None:
    # TODO:
    # 1. Создайте KafkaConsumer с JSON deserializer.
    # 2. Используйте отдельную consumer group для мониторинга.
    # 3. Накапливайте статистику за интервалы (например, 10 секунд).
    # 4. Рассчитывайте throughput и распределение latency.
    # 5. Корректно закрывайте consumer.
    raise NotImplementedError


if __name__ == "__main__":
    main()
