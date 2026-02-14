import threading
import time
import random

def sensor1():
    while True:
        value = random.randint(1, 100)
        print(f"Sensor 1: {value}")
        time.sleep(3)

def sensor2():
    i=2
    while True:
        x1 = random.random()
        y1 = random.random()
        cordinates = (x1,y1)
        print(f"Sensor 2: {cordinates}")
        print(f"second passed {i}")
        i+=2
        time.sleep(2)

def sensor3():
    while True:
        x1 = random.random()
        y1 = random.random()
        cordinates = (x1,y1)
        print(f"Sensor 2: {cordinates}")
        time.sleep(3)

t1=threading.Thread(target=sensor1)
t2=threading.Thread(target=sensor2)
t3=threading.Thread(target=sensor3)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("desss")
