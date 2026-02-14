import threading
import time
import random

def sensor1():
    while True:
        value = random.randint(1, 100)
        print(f"Sensor 1: {value}")
        time.sleep(2)

def sensor2(time):
    while True:
        x1 = random.random()
        y1 = random.random()
        cordinates = (x1,y1)
        print(f"Sensor 2: {cordinates}")
        time.sleep(time)

def sensor3(time):
    while True:
        x1 = random.random()
        y1 = random.random()
        cordinates = (x1,y1)
        print(f"Sensor 2: {cordinates}")
        time.sleep(time)

t1=threading.Thread(target=sensor1,args=2)
t2=threading.Thread(target=sensor2,args=2)
t3=threading.Thread(target=sensor3,args=2)

t1.start()
t2.start()
t3.start()

print("desss")
