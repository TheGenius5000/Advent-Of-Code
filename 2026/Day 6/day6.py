import time
import itertools

## Day 6 - Obscured Airfield
## Average runtime: ~

start_time = time.perf_counter()

with open(r"D:\GitHub\Advent-Of-Code\2026\Day 6\input.txt") as f:
  lines = f.read().splitlines()

## Part 1
# Problem: You are given connections that exist between lights. If these connections were laid out on a grid, find the middle connection between them.

# Solution: Find the vertex with the minimum eccentricity of the graph (Jordan center).

max_num = 0
connections = dict()

for line in lines:
  node,connected_nodes = line.split("-")
  node = int(node)
  connected_nodes = list(map(int, connected_nodes.split(",")))
  
  for connected_node in connected_nodes:
    if node not in connections: connections[node] = {connected_node}
    else: connections[node].add(connected_node)
    if connected_node not in connections: connections[connected_node] = {node}
    else: connections[connected_node].add(node)

def calc_eccentricity(n):
  eccentricity = 0
  visited = set()
  stack = [(n,0)]
  while len(stack) > 0:
    node,dist = stack.pop(0)
    if node in visited: continue
    visited.add(node)
    if eccentricity < dist: eccentricity = dist
    for next_node in connections[node]:
      stack.append((next_node, dist+1))
  return eccentricity

min_eccentricity = float("inf")
centre = None

for node in connections:
  eccentricity = calc_eccentricity(node)
  if eccentricity < min_eccentricity:
    centre = node
    min_eccentricity = eccentricity

print(centre)

## Part 2
# Problem: Find the coordinates of the ID 2026.

# Solution: Start with a corner and give it relative coordinates (0,0). Then, build the edges out of the parsed connections, and reorient if you don't get 1-1 connections with adjacent nodes 
#           You can find diagonals when you know where both coordinates should be.

#Bi-dict

dirs = [(0,-1), (0,1), (-1,0), (1,0)]


for k, v in connections.items():
  if len(v) == 2:
    start = k
    break

coord_to_light = {(0,0): start}
light_to_coord = {start: (0,0)}
inserted = {start}
diags_to_do = []
max_x, max_y = 0,0

initial_lights = connections[start].copy()
for dx, dy in [(1,0), (0,1)]:
  light = initial_lights.pop()
  x,y = 0,0
  while True:
    x,y = x+dx, y+dy
    coord_to_light[(x,y)] = light
    light_to_coord[light] = (x,y)
    inserted.add(light)
    new_lights = connections[light]-inserted
    if len(connections[light]) < 3: break
    if not new_lights: break
    light = next(iter(l for l in connections[light]-inserted if len(connections[l]) <= 3))
  if max_x < x: max_x = x
  if max_y < y: max_y = y

for j in range(1,max_y+1):
  for i in range(1,max_x+1):
    x0, y0 = i, j-1
    x1, y1 = i-1, j
    diag_light = next(iter((connections[coord_to_light[(x0,y0)]] & connections[coord_to_light[(x1,y1)]]) - inserted))
    coord_to_light[(i,j)] = diag_light
    light_to_coord[diag_light] = (i,j)
    inserted.add(diag_light)

print(light_to_coord[1])
print(light_to_coord[2])
print(light_to_coord[3])
print(light_to_coord[2026])

#Did it by hand via comparing rotation vectors.

end_time = time.perf_counter()

print(f"{end_time-start_time} seconds")