import time

class PaymentRequest:
    def __init__(self, request_id, student_id, amount, priority):
        self.request_id = request_id
        self.student_id = student_id
        self.amount = amount
        self.priority = priority  # "RUSH" or "NORMAL"
        self.timestamp = time.time()

    def __str__(self):
        return (f"RequestID: {self.request_id} | "
                f"Student: {self.student_id} | "
                f"Amount: {self.amount} | "
                f"Priority: {self.priority} | "
                f"Time: {self.timestamp}")        

if __name__ == "__main__":
    req = PaymentRequest(
        request_id=1,
        student_id=5,
        amount=250,
        priority="RUSH"
    )
    print(req)
