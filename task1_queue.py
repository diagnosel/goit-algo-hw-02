from __future__ import annotations

from dataclasses import dataclass
from queue import Queue
from random import choice, randint
from time import sleep


@dataclass
class Request:
    request_id: int
    client_name: str
    topic: str


class ServiceCenter:
    def __init__(self) -> None:
        self.queue: Queue[Request] = Queue()
        self.next_request_id = 1
        self.clients = [
            "Anna",
            "Maksym",
            "Olena",
            "Taras",
            "Iryna",
            "Dmytro",
        ]
        self.topics = [
            "password reset",
            "software setup",
            "billing question",
            "device diagnostics",
            "network issue",
        ]

    def generate_request(self) -> None:
        request = Request(
            request_id=self.next_request_id,
            client_name=choice(self.clients),
            topic=choice(self.topics),
        )
        self.queue.put(request)
        print(
            f"Created request #{request.request_id}: "
            f"{request.client_name} -> {request.topic}"
        )
        self.next_request_id += 1

    def process_request(self) -> None:
        if self.queue.empty():
            print("Queue is empty. No requests to process.")
            return

        request = self.queue.get()
        print(
            f"Processed request #{request.request_id}: "
            f"{request.client_name} -> {request.topic}"
        )

    def run(self, cycles: int = 10, pause_seconds: float = 0.3) -> None:
        for cycle in range(1, cycles + 1):
            print(f"\nCycle {cycle}")

            for _ in range(randint(1, 2)):
                self.generate_request()

            self.process_request()
            sleep(pause_seconds)

        print("\nFinal queue processing")
        while not self.queue.empty():
            self.process_request()


if __name__ == "__main__":
    service_center = ServiceCenter()
    service_center.run()
