# Thread = A flow of execution. Like a seperate order of instructions.
#                 However each thread takes a turn running to achieve concurrency
#                 GIL = (Global Interpreter Lock)
#                 Allows only one thread to hold the control of the Python interpreter at any one time

# CPU Bound = Program/Task spends most of it's time waiting for internal events (CPU intensive)
#             Use Multiprocessing

# IO Bound = Program/Task spends most of it's time waiting for external events (User Input, Web Scraping)
#            Use Multithreading

import threading
import time

def eat_breakfast():
    time.sleep(3)
    print("You ate breakfast")

def drink_coffee():
    time.sleep(4)
    print("You drank coffee")

def study():
    time.sleep(5)
    print("You finished studying")

x = threading.Thread(target=eat_breakfast, args=())
x.start()

y = threading.Thread(target=drink_coffee, args=())
y.start()

z = threading.Thread(target=study, args=())
z.start()

x.join()
y.join()
z.join()

# eat_breakfast()
# drink_coffee()
# study()

print(threading.active_count())
print(threading.enumerate)
print(time.perf_counter())