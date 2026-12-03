import time
from datetime import datetime

def clock():
    now = datetime.now()
    hours = now.hour
    minutes = now.minute
    seconds = now.second
    time_string = f"{hours % 12}:{minutes:02}:{seconds:02} {'AM' if hours < 12 else 'PM'}"
    print(f"The current time is: {time_string}")
    co_ = input("Do you want to see time one more time (yes/no): ")

    if co_ == "yes":
        return clock()
    
    else:
        pass



def timer():
    time_in_sec = input("Enter time for timer in seconds: ")
    if time_in_sec != int:
        return timer
    else:
        pass
    real_tie = float(time_in_sec)

    time.sleep(real_tie)

    print("Times Up!")

    co_ = input("Do you want to add one more timer (yes/no): ")

    if co_ == "yes":
        return timer()
    
    else:
        pass

while True:
    choice = input("Timer or time now: ")

    if choice == "timer" or '1'.lower():
      timer()

    elif choice == "time" or '2'.lower():
      clock()

