import time
from accounts import AccountManager
from queue_manager import BoundedQueue
from producer import Producer
from consumer import Consumer
from monitor import Monitor

stats = {
    "produced": 0,
    "consumed": 0,
    "success": 0,
    "failed": 0
}

queue = BoundedQueue(capacity=10)
account_manager = AccountManager()

producers = [
    Producer(1, queue, stats),
    Producer(2, queue, stats)
]

consumers = [
    Consumer(1, queue, account_manager, stats),
    Consumer(2, queue, account_manager, stats)
]

monitor = Monitor(queue, stats)

for p in producers:
    p.start()

for c in consumers:
    c.start()

monitor.start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nStopping system...")

    for p in producers:
        p.stop()
    for c in consumers:
        c.stop()
    monitor.stop()
