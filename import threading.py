import threading
import time
def func(delay):
    print("You got the job")
    time.sleep(delay)
a=threading.Thread(target=func, args=(5,))
b=threading.Thread(target=func, args=(6,))
a.start()
b.start()
print("Finallyyyyyyyyyyy")
a.join()
b.join()


