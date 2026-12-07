import time
import numpy as np

## Day 7 - Lava Flows
## Average runtime: ~0.033 seconds

start_time = time.perf_counter()

with open(r"input.txt") as f:
  lines = f.read().splitlines()

## Part 1
# Problem: Find the coordinates of "SHOVEL" by following the instructions given in the input as necessary.

# Solution: We can parse all the coordinates, and perform linear algebra least squares and this gives us the weights for the smallest solution for our target variable SHOVEL. Then, we can use this to multiply with the answers through linear combination and get SHOVEL.

known_coords = dict()
equations = []
unknowns = set()

#Finding all known coords first
for line in lines:
  words = line.split()
  if "at" in words:
    known_coords[words[0]] = tuple(map(int, words[-1].split(",")))

def coord_finder(var, m_int, a_int, equation_d, solx, soly):
  global unknowns, known_coords
  if var in known_coords:
    solx += m_int*known_coords[var][0]
    soly += m_int*known_coords[var][1]
  else: 
    unknowns.add(var)
    equation_d[var] = a_int
  return (solx, soly)

def solve_matrix(A, b, var):
  target = np.zeros(A.shape[1])
  target[unknowns.index(var)] = 1
  l, *_ = np.linalg.lstsq(A.T, target, rcond=None)
  result = l @ b
  nearest = np.rint(result)
  if np.isclose(result, nearest, atol=1e-20):
    result = int(nearest)
  return result

#Parsing equations
for line in lines:
  words = line.split()
  if "at" in words: continue
  equation = dict()
  if "between" in words:
    var0, var1, var2 = words[0], words[-3], words[-1] #2var0 = var1 + var2
    solx, soly = 0,0
    solx, soly = coord_finder(var0, 2, -2, equation, solx, soly)
    solx, soly = coord_finder(var1, -1, 1, equation, solx, soly)
    solx, soly = coord_finder(var2, -1, 1, equation, solx, soly)
  elif "from" in words:
    var0, ds, var1 = words[0], words[2], words[4] # var0 + ds = var1
    solx, soly = map(int, ds.split(","))
    solx, soly = coord_finder(var0, -1, 1, equation, solx, soly)
    solx, soly = coord_finder(var1, 1, -1, equation, solx, soly)
  equation["solx"] = solx
  equation["soly"] = soly
  equations.append(equation)


unknowns = sorted(unknowns)

A = np.zeros((len(equations), len(unknowns)), dtype=np.int32)

b_x = np.array([d["solx"] for d in equations])
b_y = np.array([d["soly"] for d in equations])

for i, equation in enumerate(equations):
  for var, coef in equation.items():
    if var == "solx" or var == "soly": continue
    A[i][unknowns.index(var)] = coef


print(f"{solve_matrix(A, b_x, "SHOVEL")},{solve_matrix(A, b_y, "SHOVEL")}")

## Part 2
# Problem: Find the coordinates of the giant X.

# Solution: Do it again but now find variable X.

print(f"{solve_matrix(A, b_x, "X")},{solve_matrix(A, b_y, "X")}")

end_time = time.perf_counter()

print(f"{end_time-start_time} seconds")