

import math
from functools import partial

def is_the_base_a_multiple (base_num,check_num):
    return check_num % base_num == 0

def is_multiple_of_3(in_num):
        return is_the_base_a_multiple(3,in_num)

def is_multiple_of_5(in_num):
    return is_the_base_a_multiple(5, in_num)

def Sum_of_mutiples_below(top_range) :

    total =0

    multiloop = top_range

    for i in range(multiloop):
        if is_multiple_of_3(i) or is_multiple_of_5(i):
            total += i

    print(total)

    return total










