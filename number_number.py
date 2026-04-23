import random

n = random.randint(1, 100)
c = 0

while True:
    g = int(input("Guess: "))
    c += 1
    if g > n: print("High")
    elif g < n: print("Low")
    else:
        print("Correct!", "Attempts:", c)
        break   