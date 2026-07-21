import threading
from collections import deque

class BoundedQueue:
    def __init__(self, capacity):
        self.capacity = capacity

        self.rush_queue = deque()
        self.normal_queue = deque()

        self.lock = threading.Lock()
        self.empty_slots = threading.Semaphore(capacity)
        self.filled_slots = threading.Semaphore(0)

    def put(self, request):
        self.empty_slots.acquire()

        with self.lock:
            if request.priority == "RUSH":
                self.rush_queue.append(request)
                print(f"[QUEUE] RUSH request added | Size: {self.size()}")
            else:
                self.normal_queue.append(request)
                print(f"[QUEUE] NORMAL request added | Size: {self.size()}")

        self.filled_slots.release()

    def get(self, force_normal=False):
        self.filled_slots.acquire()

        with self.lock:
            if force_normal and self.normal_queue:
                request = self.normal_queue.popleft()
            elif self.rush_queue:
                request = self.rush_queue.popleft()
            else:
                request = self.normal_queue.popleft()

            print(f"[QUEUE] Request removed | Size: {self.size()}")

        self.empty_slots.release()
        return request

    def size(self):
        return len(self.rush_queue) + len(self.normal_queue)

if __name__ == "__main__":
    from request import PaymentRequest
    import time

    queue = BoundedQueue(capacity=3)

    queue.put(PaymentRequest(1, 1, 100, "RUSH"))
    queue.put(PaymentRequest(2, 2, 200, "NORMAL"))
    queue.put(PaymentRequest(3, 3, 150, "RUSH"))

    print("Queue full, next put will block for 2 seconds...\n")
    time.sleep(2)

    queue.get()
    queue.get()
    queue.get()
