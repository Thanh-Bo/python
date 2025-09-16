import time 
from datetime import datetime
from playsound import playsound 
def check(alarm_clock) :
    print(f"Time alarm will go off: {alarm_clock}")
    while True : 
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"Current time : {current_time}", end="\r")
        if current_time == alarm_clock : 
            playsound('basic.wav')
            break
        time.sleep(1)
alarm_clock = input("Enter the alarm time in '%H:%M:%S format' : ")
check(alarm_clock)