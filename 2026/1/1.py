import time
from mymodules.aoc import *
from collections import deque
import numpy as np
import os
os.chdir(os.path.dirname(__file__))

START_TIME = time.time()

texte = read_input("input")

temp = [int(i) for i in texte.splitlines()]

d = dict()
for i in temp:
	d[i] = d.get(i, 0) + 1

L = list(d.items())

L.sort(key=lambda a: a[1], reverse=True)
print("Partie 1 :", L[0][0]*L[1][0]*L[2][0])

L.sort(key=lambda a: a[1], reverse=False)
print("Partie 1 :", L[0][0]*L[1][0]*L[2][0])

print(f"[{int((time.time()-START_TIME)*1000)}ms]")
