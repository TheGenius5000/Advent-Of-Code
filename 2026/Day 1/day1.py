import time
import math

## Day 1 - Dusty Shed
## Average runtime: 0.002 seconds

start_time = time.perf_counter()

with open(r"input.txt") as f:
  lines = f.read().splitlines()

## Part 1
# Problem: Find the three most common IDs and multiply them. 

# Solution: Do that, maybe add all to frequency dictionary for prior work.

numbers = list(map(int, lines))
freq = {n: 0 for n in set(numbers)}

for n in numbers:
  freq[n] += 1

freq_tuples = sorted(list(freq.items()), key=lambda x: x[1])

ans1 = math.prod((x for x, _ in freq_tuples[-3:]))
print(ans1)

## Part 2
# Problem: Mutliply the three least common IDs together.

# Solution: Take the tuples from the first 3 instead of the last 3. (Prior work paid off!)

ans2 = math.prod((x for x, _ in freq_tuples[:3]))
print(ans2)



end_time = time.perf_counter()

print(f"{end_time-start_time} seconds")