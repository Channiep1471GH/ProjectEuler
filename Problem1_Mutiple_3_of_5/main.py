
prompt = """
If we list all the natural number below 10 that are multiples of 3 or 5 we get 3,5,6,9.

the sum of these multiples is 23.

find the sum of all the multiples of 3 or 5 below 1000.

"""
from solution import Sum_of_mutiples_below

if __name__ == '__main__':
    print("problem 1")
    print(prompt)
    print("what is the sum of multiples for 3 or 5 below 10")
    print(f"solution = {Sum_of_mutiples_below(10)}")

    print("what is the sum of multiples for 3 or 5 below 20")
    print(f"sum of multiples = {Sum_of_mutiples_below(20)}")

    print("what is the sum of multiples for 3 or 5 below 30")
    print(f"sum of multiples = {Sum_of_mutiples_below(30)}")

    print("what is the sum of multiples for 3 or 5 below 1000")
    print(f"sum of multiples = {Sum_of_mutiples_below(1000)}")

