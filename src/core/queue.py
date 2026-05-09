from abc import ABC, abstractmethod
from collections import deque
from typing import Optional


class BaseQueue(ABC):
    
    @abstractmethod
    def enqueue(job_id: int):
        pass

    @abstractmethod
    def dequeue():
        pass

class InMemoryQueue(BaseQueue):
    def __init__(self):
        self._queue = deque()

    def enqueue(self, job_id: int) -> None:
        self._queue.append(job_id)

    def dequeue(self) -> Optional[int]:
        if not self._queue:
            return None
        return self._queue.popleft()

import pika

class RabbitMqQueue(BaseQueue):
    def __init__(self, ):
        self.connection_params = pika.ConnectionParameters("localhost", port=5672)
        self.connection = pika.BlockingConnection(parameters=self.connection_params)

        self.channel = self.connection.channel()
        self.channel.queue_declare(queue="email_jobs", durable=True)

    def enqueue(self, job_id: int):
        print(f"Enqueueing job {job_id}")
        
        self.channel.basic_publish(
            exchange="",
            routing_key="email_jobs",
            body=str(job_id)
        )

    def dequeue(self):
        method_frame, header_frame, body = self.channel.basic_get(
            queue="email_jobs"
        )

        if method_frame is None:
            return None
        
        self.channel.basic_ack(method_frame.delivery_tag)

        return int(body.decode())
    

queue = RabbitMqQueue()