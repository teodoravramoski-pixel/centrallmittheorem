import random
import statistics
from collections import Counter

# Central limit theory. Something I learned in my statistics class. I used what I learned in my python class to make a program that shows how it works Python has modules like random, statistics, math, turtle, etc. So I used them to get my numbers. 
# If you roll one dice, every number has an equal chance of being rolled. But if we were to roll 5 dice, in my script I made it to be done 20000 times, we can see a bell curve form. We can also get information like the mean, standard deviation, and median.

NUM_DICE = 5
ROLLS = 20000


def roll_total():
    return sum(random.randint(1, 6) for _ in range(NUM_DICE))


totals = [roll_total() for _ in range(ROLLS)]
counts = Counter(totals)

print(f"Rolling {NUM_DICE} dice, {ROLLS} times, and adding them up\n")

# each # is about 50 rolls (To make the graph more readable, and to see the bell curve physically.)
for total in range(NUM_DICE, NUM_DICE * 6 + 1):
    bar = "#" * (counts[total] // 50)
    print(f"{total:3} | {bar} {counts[total]}")

print()
print(f"Mean:     {statistics.mean(totals):.2f}")
print(f"Std dev:  {statistics.stdev(totals):.2f}")
print(f"Median:   {statistics.median(totals)}")
print()
print(f"Expected mean is {NUM_DICE * 3.5} (3.5 per die).")
