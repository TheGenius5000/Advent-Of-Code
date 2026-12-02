import time

## Day 2 - Fulminating Farmland
## Average runtime: ~0.0017 seconds

start_time = time.perf_counter()

with open(r"input.txt") as f:
  text = f.read().strip()

## Part 1
# Problem: Calculate the total distance as a robot goes past waypoints in the input (path is roygbv repeated)

# Solution: Store the place of each colour and add a difference between places onto a total. Do this for every colour.

colour_map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
current_colour = "r"
distance = 0

def add_offset(offset1, offset2):
  return (offset1 - offset2) % 6

for colour in text:
  if colour == current_colour:
    distance += 6
    continue
  colour_offset = colour_map[colour]
  current_colour_offset = colour_map[current_colour]
  distance += add_offset(colour_offset, current_colour_offset) 

  current_colour = colour

print(distance)

## Part 2
# Problem: Rearrange the input sequence so as to maximise the amount of times a robot will move.

# Solution: Collect all the colours together into a frequency dict. Then calculate distance with this in mind, the next colour to choose is the furthest away from that colour (THAT IS AVAILABLE).

colours_to_choose = "rvbgyo"

freq_colours = {col: 0 for col in "roygbv"}

for colour in text:
  freq_colours[colour] += 1

max_distance = 6*freq_colours[colours_to_choose[0]]
colour_index = 0
prev_colour = colours_to_choose[0]
for colour in colours_to_choose[1:]:
  if freq_colours[colour] == 0: continue
  max_distance += add_offset(colour_map[colour], colour_map[prev_colour])
  max_distance += 6*freq_colours[colour]-6
  prev_colour = colour

print(max_distance)

end_time = time.perf_counter()

print(f"{end_time-start_time} seconds")