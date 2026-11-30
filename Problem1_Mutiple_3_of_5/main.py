
prompt = """
If we list all the natural number below 10 that are multiples of 3 or 5 we get 3.5,6,9.

the sum of these multiples is 23.

find the sum of all the multiples of 3 or 5 below 1000.

"""
from solution import Sum_of_mutiples_below

if __name__ == '__main__':
    print("problem 1")
    print(prompt)
    print(f"solution = {Sum_of_mutiples_below(20)}")