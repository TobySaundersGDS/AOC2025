#!/usr/bin/env python3

import tools
import math
import sys

def find_bad_product_ids(product_ids):
    list_of_product_ids = product_ids.split(',')
    total = 0
    for product_id_range in list_of_product_ids:
        range_ends = product_id_range.split('-')
        start_range = range_ends[0]
        end_range = range_ends[1].strip()
        #print('starts at ',start_range, ' ends at ', end_range)
        max_digits_to_find=0
        start_range_digits = len(start_range)
        if start_range_digits == 1:
            start_range = 10
        #print('start_range_digits = ', start_range_digits)
        end_range_digits = len(end_range)
        #print('end_range_digits = ', end_range_digits)
        #if start_range_digits % 2 == 0:
        #    max_digits_to_find = int(start_range_digits/2)
        #if end_range_digits % 2 == 0:
        max_digits_to_find = int(math.floor(end_range_digits/2))
        #print('need to check ',max_digits_to_find, ' digits')
        for i in range(int(start_range), int(end_range)+1 ):
            #print('checking ', i)
            total = total + match_all_digits(i, max_digits_to_find)

    return total

def match_digits(number_to_check, digits_to_find):
    #print('checking ', number_to_check,' for ', digits_to_find, ' digits')
    first_half = math.floor( number_to_check / pow(10,digits_to_find) )
    #print('first half ', first_half)
    second_half = number_to_check - ( pow( 10,digits_to_find ) * first_half)
    #print('second half ', second_half)
    if first_half == second_half:
        #print('found:', number_to_check)
        return number_to_check
    else:
        return 0

def match_all_digits(number_to_check, digits_to_find):
    number_to_check_array = list(map(int,str(number_to_check)))
    for i in range(digits_to_find):
        is_repeater = 1
        if len(number_to_check_array) % (i+1) != 0:
            is_repeater = 0
            continue
        #sys.stderr.write('i is now ' + str(i) + '\n')
        #print('i is now ',i)
        first_check = number_to_check_array[0:i+1]
        #sys.stderr.write('first_check is now ' + str(first_check) + '\n')
        #sys.stderr.write('j range is now ' + str(range(1,math.floor(len(number_to_check_array)/(i+1)))) + '\n')

        for j in range(1,int(len(number_to_check_array)/(i+1))):
            #if (j+2*i+2) > len(number_to_check_array):
            #    is_repeater = 0
            #    continue
            #sys.stderr.write('j is now ' + str(j) + '\n')
            second_check = number_to_check_array[ j*(i+1) : (j+1)*(i+1) ]
            #sys.stderr.write('second_check is now ' + str(second_check) + '\n')
            if  first_check != second_check:
                #sys.stderr.write('isn\'t repeater' + '\n')
                is_repeater = 0
        if is_repeater == 1:
            sys.stderr.write('is repeater ' + str(number_to_check) + '\n')
            return number_to_check
    return 0


my_product_ids = tools.fetch_input('https://adventofcode.com/2025/day/2/input')
print(find_bad_product_ids(my_product_ids))



