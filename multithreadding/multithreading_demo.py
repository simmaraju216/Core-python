""""""
"""
1. What is Multithreading in Python?
Multithreading is a technique that allows a single Python program to execute multiple threads concurrently.

A thread is the smallest unit of execution within a process.

In simple words:

Instead of performing one task at a time, we can create multiple threads to handle multiple tasks.
"""

"""

2. What is a Process?
Before understanding threads, we need to understand processes.

A process is an instance of a running program.

Examples:
- Running Chrome browser.
- Running VS Code.
- Running a Python application.
- Running a MySQL server.
Each process has its own memory space and resources.
What is a Thread?
A thread is an execution unit inside a process.
A process can contain multiple threads.
"""

"""
8. What is Concurrency?
Concurrency means multiple tasks make progress during overlapping periods.

Example:
- Thread 1 downloads a file.
- Thread 2 reads another file.
- Thread 3 processes a request.
The operating system and Python runtime schedule their execution.
"""


"""
9. What is Parallelism?
Parallelism means multiple tasks execute at exactly the same time, generally on different CPU cores.
"""
"""

10. What is the GIL in Python?
Very Important for Interviews
GIL stands for Global Interpreter Lock.

In traditional GIL-enabled CPython builds, 
the GIL is a mechanism that allows only one thread at a time to execute Python bytecode within a given interpreter.

Even if you create multiple threads, 
CPU-bound Python code generally does not execute in parallel across multiple CPU cores in a standard GIL-enabled CPython interpreter.
"""
"""
12. What is a Race Condition?
A race condition occurs when multiple threads access and modify shared data, 
and the final result depends on the timing or order of their execution.
"""

"""
13. What is Lock in Python?
A Lock ensures that only one thread at a time can enter a protected section of code.
"""
"""
14. What is RLock?
RLock means Reentrant Lock.

It allows the same thread to acquire the same lock multiple times.
"""

"""
20. What is Daemon Thread?
A daemon thread is a background thread that does not prevent the Python program from exiting when no non-daemon threads remain.
"""
#Class Thread

#thread

# threadpool executor


# from threading import Thread
# import time

# class A(Thread):
#     def run(self):
#         for i in range(10):
#             print(i)
#             time.sleep(1)
# obj=A()
# obj1=A()
# obj.start()
# obj1.start()
# obj.join()# joining obj thread to main thread
# obj1.join()
# print("hello")
#
import threading
import time



# def fun(name,x):
#     for i in range(x):
#         print(f"{name}: {i}")
#         time.sleep(1)
# t1=threading.Thread(target=fun,name="thread1",args=("thread-1",10))
# t2=threading.Thread(target=fun,name="thread2",args=("thread-2",10))
# t1.start()
# t2.start()
# # t1.join()
# # t2.join()
#
# print(t1.is_alive())
# print(t2.is_alive())
#
# print("Main thread is ended")

x=0
# def fun1(a):
#     global x
#     for i in range(a):
#         x+=1
#         print(threading.current_thread().name)
#         time.sleep(0.001)
# fun1(10)#
# fun1(10)#
# t1=threading.Thread(target=fun1,name="x",args=(10,))
# t2=threading.Thread(target=fun1,name="y",args=(10,))
# t1.start()
# t2.start()
# t1.join()
# t2.join()
# print(x)

l=threading.Lock()
def fun1(a):
    global x
    for i in range(a):
        with l:
            x+=1
            print(threading.current_thread().name)
            time.sleep(0.001)

t1=threading.Thread(target=fun1,name="Thread-1",args=(10,))
t2=threading.Thread(target=fun1,name="Thread-2",args=(10,))
t1.start()
t2.start()
t1.join()
t2.join()
print(x)

"""
16. What is Semaphore?
A Semaphore controls how many threads can access a resource simultaneously.
"""

# s=threading.Semaphore(3)
# def fun(name,x):
#     for i in range(x):
#         with s:
#             print(name,i)
#             time.sleep(0.5)
#
# l=[threading.Thread(target=fun,args=(f"Thread-{i}",10)) for i in range(1,11)]
# for t in l:
#     t.start()
# for t in l:
#     t.join()
# print("Main thread ends")



# pubsub -> event, condition

"""
18. What is a Condition?
A Condition allows threads to wait until a particular condition becomes true.
It is useful when threads need to coordinate their activities.
"""
# c=threading.Condition()
# l=[]
# def publish():
#     print("publish is started")
#     with c:
#         time.sleep(5)
#         l.append("item")
#         c.notify()
#     print("publish is done")
#
# def consume():
#     print("consume is started")
#     with c:
#         while not l:
#             c.wait()
#         print(l[0])
#     print("consume is done")
#
# t=threading.Thread(target=publish)
# t1=threading.Thread(target=consume)
# t.start()
# t1.start()


"""
17. What is Event in Python?
An Event is used for communication between threads.

One thread can signal another thread when a particular condition occurs.
"""
# e=threading.Event()
#
# def fun():
#     print("fun is started")
#     e.wait()
#     time.sleep(1)
#     print("fun is done")
# t=threading.Thread(target=fun)
# t.start()
# time.sleep(5)
# e.set()

# def fun():
#     print("hello")
#     for i in range(10):
#         print(f"Thread - {i}")
# t= threading.Timer(5, fun)
# t.start()



# def fun2():
#     raise ValueError("threading error")
#
# t=threading.Thread(target=fun2)
# t.start()
# for i in range(10):
#     print("hello world")

"""
21. What is ThreadPoolExecutor?

ThreadPoolExecutor is a high-level interface for managing multiple threads.

Instead of creating threads manually, we can use a thread pool.
"""
from concurrent.futures import ThreadPoolExecutor
# def fun(x):
#     time.sleep(1)
#     # print(x)
#     return x
#
# with ThreadPoolExecutor(max_workers=3) as executor:
#     t = executor.submit(fun, 10)
#
#     l = executor.map(fun, [1, 12, 18, 135, 6543])
#
#     print(t.result())
#

#     for i in l:
#         print(i)

"""
19. What is a Queue in Multithreading?
Queue is used to exchange data safely between multiple threads.

Python provides the queue module.
"""
# import threading
# import queue
#
# q = queue.Queue()
#
# def producer():
#     for i in range(5):
#         q.put(i)
#         print("Produced:", i)
#
# def consumer():
#     while True:
#         item = q.get()
#
#         try:
#             if item is None:
#                 break
#
#             print("Consumed:", item)
#
#         finally:
#             q.task_done()
#
# t1 = threading.Thread(target=producer)
# t2 = threading.Thread(target=consumer)
#
# t1.start()
# t2.start()
#
# t1.join()
#
# q.put(None)
#
# q.join()
#
# t2.join()


"""
Multi processong
"""
#
# import multiprocessing
# def fun(x):
#     time.sleep(1)
#     for i in range(x):
#         print(i)
# def fun1():
#     t1=threading.Thread(target=fun, args=(10000,))
#     t2=threading.Thread(target=fun, args=(20000,))
#     t1.start()
#     t2.start()
#
# if __name__ == '__main__':
#     p1=multiprocessing.Process(target=fun1,args=())
#     p2 = multiprocessing.Process(target=fun1, args=())
#     p3 = multiprocessing.Process(target=fun1, args=())
#     p4 = multiprocessing.Process(target=fun1, args=())
#     p5 = multiprocessing.Process(target=fun1, args=())
#     p1.start()
#     p2.start()
#     p3.start()
#     p4.start()
#     p5.start()
#     p1.join()
#     p2.join()
#     p3.join()
#     p4.join()
#     p5.join()
#     print("Main thread done")