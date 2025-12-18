#!/usr/bin/env python3

import tools
import math
import sys

def find_largest_joltage(joltages):
    joltage_list = tools.split_by_line(joltages)
    sum_total_batts = 0
    for battery_bank in joltage_list:
        total_batts = []
        sys.stderr.write('battery_bank= ' + battery_bank)
        battery_array = list(map(int,str(battery_bank)))
        sys.stderr.write('battery_array = ' + str(battery_array))
        k=12
        lastbattpos = -1
        while k > 0:
            if lastbattpos + k + 1 > len(battery_array):
                total_batts.append(battery_bank[lastbattpos + 1])
                lastbattpos = lastbattpos + 1
                sys.stderr.write('added batt1last=' + str(battery_bank[len(battery_bank)-k]) + ' ' + 'poslast=' + str(lastbattpos) + ' k=' +str(k) + '\n')
            else:
                batt1 = 0
                #batt2 = battery_array[len(battery_array)-1]
                sys.stderr.write('battery_array length = ' + str(len(battery_array))  + '\n')
                for i in range(len(battery_array)-k,lastbattpos,-1):
                    sys.stderr.write('battery_array = ' + str(battery_array[i]) +' index = ' + str(i)  + '\n')
                    if battery_array[i] >= batt1:
                        batt1 = battery_array[i]
                        lastbattpos = i
                        sys.stderr.write('batt1=' + str(batt1) + ' ' + 'pos=' + str(lastbattpos) + '\n')
                #for j in range(1, lastbattpos):
                #    if battery_array[len(battery_array)-j] > batt2:
                #        batt2 = battery_array[len(battery_array)-j]
                #        sys.stderr.write('batt2=' + str(batt2) + ' ' + 'pos=' + str(j) + '\n')
                #        lastbattpos = j
                total_batts.append(batt1)
                sys.stderr.write('added: batt1=' + str(batt1) + ' ' + 'pos=' + str(lastbattpos) + ' k=' +str(k) + '\n')
                #total_batts.append(batt2)
            #sys.stderr.write('totalbatts+=' + str(batt1) + str(batt2) + '\n')
            k = k - 1
        sys.stderr.write('totalbatts+=' + ''.join(map(str,total_batts)) + '\n')
        sum_total_batts = sum_total_batts + int(''.join(map(str,total_batts)))
    return sum_total_batts

def main():
    joltages = tools.fetch_input('https://adventofcode.com/2025/day/3/input')
    print(find_largest_joltage(joltages))

if __name__ == "__main__":
    main()