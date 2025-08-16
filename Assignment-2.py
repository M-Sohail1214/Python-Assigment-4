# Countdown Timer
for i in range(10, -1, -1):  # Start from 10, go down to 0
    if i == 5:
        continue   # Skip 5
    elif i == 0:
        print("Time's up!")  # When countdown finishes
    else:
        print(i)
