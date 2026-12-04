import time
import itertools

## Day 4 - Perilous Pier
## Average runtime: ~

start_time = time.perf_counter()

with open(r"input.txt") as f:
  lines = list(map(list, f.read().splitlines()))

## Part 1
# Problem: Try and find the minimum colours for a repeating sequence that fits each of the instructions.

# Solution: Start with number of unique colours, then add more to the permutations to see whatever can fit. 

num_instructions = 0

def parity_check(instruction, line):
  colour_hash = set("roygbv")
  colour_offset = 0
  while colour_offset < len(line):
    for i_ch, l_ch in zip(instruction, line[colour_offset:]):
      if all([i_ch in colour_hash, l_ch in colour_hash, i_ch != l_ch]): return False
    colour_offset += len(instruction)
  return True



for line in lines:
  available_colours = set(line) - set("?")
  colour_size = len(available_colours)
  if colour_size <= 1:
    num_instructions += 1
    continue
  instructions = ["".join(p) for p in itertools.permutations(available_colours)]
  while True:
    for instruction in instructions:
      if parity_check(instruction, line):
        num_instructions += colour_size
        break
    else:
      colour_size += 1
      instructions = ["".join(p) for p in itertools.product(available_colours, repeat=colour_size) if set(p) == available_colours]
      continue
    break
  
print(num_instructions)

## Part 2
# Problem: Find the minimum sequence required to make the entire string of the binary code fit.

# Solution: This is the approach that AoC must've wanted you to do for part 1 also. Build up the sequence by adding in new characters if it does not fit.

big_line = "".join("".join(l) for l in lines)

instruction_size = 1
while True:
  instruction = big_line[:instruction_size]
  if set(instruction) == set("?"):
    instruction_size += 1
    continue
  if parity_check(instruction, big_line): break
  instruction_size += 1

print(instruction_size)


end_time = time.perf_counter()

print(f"{end_time-start_time} seconds")