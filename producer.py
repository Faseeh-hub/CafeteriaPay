import threading
import time
import random
from request import PaymentRequest

class Producer(threading.Thread):
    def __init__(self, producer_id, queue, stats):
        super().__init__()
        self.producer_id = producer_id
        self.queue = queue
        self.stats = stats
        self.running = True

    def run(self):
        while self.running:
            time.sleep(random.uniform(0.5, 2))  # random delay

            request_id = self.stats["produced"] + 1
            student_id = random.randint(1, 20)
            amount = random.randint(50, 300)
            priority = random.choice(["RUSH", "NORMAL"])

            request = PaymentRequest(
                request_id=request_id,
                student_id=student_id,
                amount=amount,
                priority=priority
            )

            self.queue.put(request)

            self.stats["produced"] += 1
            print(f"[PRODUCER-{self.producer_id}] Produced {priority} request "
                  f"for Student {student_id} Amount {amount}")

    def stop(self):
        self.running = False

if __name__ == "__main__":
    from queue_manager import BoundedQueue

    stats = {"produced": 0}
    queue = BoundedQueue(capacity=5)

    p1 = Producer(1, queue, stats)
    p2 = Producer(2, queue, stats)

    p1.start()
    p2.start()

    time.sleep(6)

    p1.stop()
    p2.stop()
