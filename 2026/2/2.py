import time
from mymodules.aoc import *
from collections import deque
import os
os.chdir(os.path.dirname(__file__))

START_TIME = time.time()

program = read_input("input")

waypoints = "roygbv"
res = 0
position = 0

for color in program:
	new_position = waypoints.index(color)
	distance = (new_position - position) % 6
	distance = 6 if distance==0 else distance

	res += distance
	position = new_position

print("Partie 1 :", res)

stock = {}
for i in program:
	stock[i] = stock.get(i, 0) + 1

total = len(program)
position = 0
res = 0

for _ in range(total):

	new_position = position
	while stock.get(waypoints[new_position], 0) == 0:
		new_position = (new_position - 1) % 6

	stock[waypoints[new_position]] -= 1
	
	distance = (new_position - position) % 6
	distance = 6 if distance==0 else distance
	
	res += distance
	position = new_position

print("Partie 2 :", res)

print(f"[{int((time.time()-START_TIME)*1000)}ms]")
