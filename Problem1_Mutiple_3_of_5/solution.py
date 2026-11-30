

import math
from functools import partial

def Sum_of_mutiples_below(top_range) :

    no_of_3s =  (top_range - 1)/3
    no_of_5s =  (top_range -1)/5

    count3 = 0
    count5 = 0
    total3 = 0
    total5 = 0
"""
    for i in range(top_range):
        if i%3 = 0
            no_of_3s = count3 + 1
            total3 = total3 + i
        if 1%5 = 0

"""


"""def is_multiple_of_5(in_num):
    return in_num % 5 == 0

"""
def is_the_base_a_multiple (base_num,check_num):
    return check_num % base_num == 0

def is_multiple_of_3(in_num):
        return is_the_base_a_multiple(3,in_num)

def is_multiple_of_5(in_num):
    return is_the_base_a_multiple(5, in_num)


