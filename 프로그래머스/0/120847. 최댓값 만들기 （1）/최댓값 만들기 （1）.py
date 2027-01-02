from math import prod

def solution(numbers):
    return prod(sorted(numbers, reverse = True)[:2])