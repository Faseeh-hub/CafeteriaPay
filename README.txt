CafeteriaPay – Real-Time Payment Queue Processing System
Operating Systems Project

Description:
This project simulates a real-time cafeteria payment system using Operating System concepts.
Multiple POS counters generate payment requests that are processed by backend workers.
The system ensures safe concurrency, avoids race conditions, and provides fair scheduling.

Concepts Used:
- Multithreading
- Producer–Consumer Problem
- Semaphores
- Mutex Locks
- Bounded Queue
- Priority Scheduling

How to Run:
1. Install Python
2. Open terminal in project folder
3. Run command:
   python main.py
4. Press Ctrl + C to stop

Files:
main.py          - Main system execution
accounts.py      - Student wallet accounts
request.py       - Payment request structure
queue_manager.py - Bounded queue with semaphores
producer.py      - POS counters
consumer.py      - Worker threads
monitor.py       - System monitor

Note:
This project is created for academic purposes only.
