"""
Show all prime numbers from a to b
"""

import argparse
import math
import sys
from sys import argv


def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    else:
        midpoint = math.floor(n / 2) + 1
        result = all(n % divisor != 0 for divisor in range(2, midpoint))
        return result


def main() -> list[int]:
    parser = argparse.ArgumentParser(description='Show all prime numbers from a to b')

    parser.add_argument('number1', type=int, help='Start number')
    parser.add_argument('number2', type=int, help='End number')
    parser.add_argument('-v', '--verbose', action='store_true', help='Enable verbose output')

    filtered_args = [arg for arg in argv[1:] if len(arg) > 0]
    parsed_args = parser.parse_args(filtered_args)

    verbose = bool(parsed_args.verbose)
    number1 = parsed_args.number1
    number2 = parsed_args.number2

    if verbose:
        for key, value in vars(parsed_args).items():
            print(f'{key}: {value}')

    primes = []
    for number in range(number1, number2 + 1):
        if is_prime(number):
            primes.append(number)

    result = primes

    if verbose:
        print(f'Numbers up to {number1}: ', ', '.join(map(str, result)))
    return result


if __name__ == '__main__':
    result = main()
    print(result)
    sys.exit(0)
