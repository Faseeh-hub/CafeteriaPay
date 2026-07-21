import threading
import time
from accounts import AccountManager

class Consumer(threading.Thread):
    def __init__(self, consumer_id, queue, account_manager, stats):
        super().__init__()
        self.consumer_id = consumer_id
        self.queue = queue
        self.account_manager = account_manager
        self.stats = stats
        self.running = True

    def run(self):
        rush_count = 0
        while self.running:
            force_normal = rush_count >= 2

            request = self.queue.get(force_normal=force_normal)

            if request.priority == "RUSH":
                rush_count += 1
            else:
                rush_count = 0

            account = self.account_manager.get_account(request.student_id)
            success = account.deduct(request.amount)

            if success:
                self.stats["success"] += 1
                print(
                    f"[CONSUMER-{self.consumer_id}] SUCCESS | "
                    f"{request.priority} | Student {request.student_id} "
                    f"paid {request.amount}"
                )
            else:
                self.stats["failed"] += 1
                print(
                    f"[CONSUMER-{self.consumer_id}] FAILED | "
                    f"{request.priority} | Student {request.student_id} "
                    f"insufficient balance"
                )

            self.stats["consumed"] += 1
            time.sleep(1)  # simulate processing time

    def stop(self):
        self.running = False

if __name__ == "__main__":
    from queue_manager import BoundedQueue
    from producer import Producer

    stats = {
        "produced": 0,
        "consumed": 0,
        "success": 0,
        "failed": 0
    }

    queue = BoundedQueue(capacity=5)
    account_manager = AccountManager()

    p1 = Producer(1, queue, stats)
    p2 = Producer(2, queue, stats)

    c1 = Consumer(1, queue, account_manager, stats)
    c2 = Consumer(2, queue, account_manager, stats)

    p1.start()
    p2.start()
    c1.start()
    c2.start()

    time.sleep(10)

    p1.stop()
    p2.stop()
    c1.stop()
    c2.stop()
