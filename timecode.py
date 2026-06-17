import time
timestamp=time.strftime("%H:%M:%S")
print(timestamp)
if(timestamp>"12:00:00" and timestamp<"16:00:00"):
    print("Good Afternoon")
elif(timestamp>"16:00:00" and timestamp<"20:00:00"):
    print("Good Evening")
elif(timestamp>"20:00:00" and  timestamp<"24:00:00"):
    print("Good Night")
else:
    print("Good Morning")
