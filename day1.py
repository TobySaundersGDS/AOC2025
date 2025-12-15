#!/usr/bin/env python3

import tools
import math

my_combo = tools.split_by_line(tools.fetch_input('https://adventofcode.com/2025/day/1/input'))

def find_zeros(combo):
    now = 50
    times_zeroed = 0
    for turn in combo:
        new_dial=0
        if turn[0] == "L":
            new_dial = now - int(str(turn.lstrip('L')))
        if turn[0] == "R":
            new_dial = now + int(str(turn.lstrip('R')))


        #part two
        if new_dial >= 100:
            times_zeroed += math.floor(new_dial/100)
        if new_dial <= 0:
            if now != 0:
                times_zeroed += 1
            times_zeroed += math.floor(abs(new_dial/100))

        #/part two
        now = new_dial % 100
        #if now == 0:
        #    times_zeroed += 1
    return times_zeroed

my_zeroed = find_zeros(my_combo)
print(my_zeroed)
