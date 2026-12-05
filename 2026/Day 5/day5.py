import time
import functools
import itertools
import operator

## Day 5 - Rhythmic Factory 
## Average runtime: ~0.025 seconds

start_time = time.perf_counter()

with open(r"input.txt") as f:
  line = [x.strip("[]") for x in f.read().split()]

## Part 1
# Problem: Find the sum of all the reachable numbers from three button presses from the code. 

# Solution: Generate permutations of the buttons up to length 3 and find and add all the numbers.

#Implementation of the buttons
def replace(a, b, n):
  return int(str(n).replace(str(a),str(b)))

def append(n, a):
  return n*10+a

def to_oct(n): 
  return int(oct(n)[2:])

def bksp(n):
  return n//10

def divfloor(a,b):
  return a//b

def id(n):
  return n

buttons = []

for button_inp in line:
  if button_inp == "oct":
    buttons.append(to_oct)
  elif button_inp == "bksp":
    buttons.append(bksp)
  elif "*" in button_inp:
    buttons.append(functools.partial(operator.mul, int(button_inp[1:])))
  elif "/" in button_inp:
    buttons.append(functools.partial(divfloor, b=int(button_inp[1:])))
  elif "->" in button_inp:
    num0, num1 = map(int, button_inp.split("->"))
    buttons.append(functools.partial(replace, num0, num1))
  elif button_inp.isdigit():
    buttons.append(functools.partial(append, a=int(button_inp)))

ans1 = 0
answer_set = set()

for r in range(4):
  for button_seq in itertools.product(buttons, repeat=r):
    n = 0
    for button in button_seq:
      n = button(n)
    answer_set.add(n)

print(sum(answer_set))

## Part 2
# Problem: Find every number that could be created, up to a limit of 4 digits.

# Solution: We can reuse answers from part 1. We can do BFS until we see something already in the set or we get a nothing reponse (outcome would've been >= 10000).

ans2 = 0

numbers_to_do = answer_set.copy()

while len(numbers_to_do) > 0:
  current_number = numbers_to_do.pop()
  for button in buttons:
    new_number = button(current_number)
    if any([new_number in numbers_to_do, new_number in answer_set, new_number >= 10000]): continue
    numbers_to_do.add(new_number)
    answer_set.add(new_number)

print(sum(answer_set))

end_time = time.perf_counter()

print(f"{end_time-start_time} seconds")