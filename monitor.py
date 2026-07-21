import threading
import time

class Monitor(threading.Thread):
    def __init__(self, queue, stats):
        super().__init__()
        self.queue = queue
        self.stats = stats
        self.running = True

    def run(self):
        while self.running:
            print("\n--- SYSTEM STATUS ---")
            print(f"Queue Size: {self.queue.size()}")
            print(f"Produced: {self.stats['produced']}")
            print(f"Consumed: {self.stats['consumed']}")
            print(f"Success: {self.stats['success']}")
            print(f"Failed: {self.stats['failed']}")
            print("---------------------\n")
            time.sleep(5)

    def stop(self):
        self.running = False
