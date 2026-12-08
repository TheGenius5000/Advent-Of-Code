import time
import math

## Day 8 - Word Pass
## Average runtime: ~0.00025 seconds

start_time = time.perf_counter()

with open(r"D:\GitHub\Advent-Of-Code\2026\Day 8\input.txt") as f:
  lines = f.read().splitlines()

## Part 1
# Problem: Find the password from a cryptographic method which is explained on the webpage (add 1 letter from the 1st letter, add 2 letters from the 2nd letter, etc.)

# Solution: Generate the password until we have reached the appropriate length. (Redone with part 2)

password_start = int(lines[1].split(":")[1].strip())
password_length = int(lines[2].split(":")[1].strip())
seed = lines[0].split(":")[1].strip() 

## Part 2
# Problem: Find the password when the password start is at 100000000000000 extra.

# Solution: We may need to create a new algorithm that derives the character from the original seed instead.

def sum_consec_numbers(n):
  return (n**2 + n) // 2

def do_password(password_start, password_length):
  global seed
  password = []
  for i in range(password_length):
    index = password_start+i
    while index > len(seed):
      index -= len(seed)
      #index = int(math.ceil(nth_f := (-1+math.sqrt(1-4*2*(-index)))/2) + (sum_consec_numbers(math.ceil(nth_f)) - index))
      k = (-1+math.isqrt(1+4*2*index))//2
      if sum_consec_numbers(k) < index: k += 1
      k += sum_consec_numbers(k) - index
      index = k 
    password.append(seed[index-1])
  return "".join(password)

print(do_password(password_start, password_length))
print(do_password(password_start+100000000000000, password_length))

end_time = time.perf_counter()

print(f"{end_time-start_time} seconds")