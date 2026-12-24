"""
Show all numbers up to a given number
"""

import argparse
import sys
from sys import argv


def main() -> list[int]:
    parser = argparse.ArgumentParser(description='Show all numbers up to a given number')

    parser.add_argument('number1', type=int, help='Number up to which to show all numbers')
    parser.add_argument('-v', '--verbose', action='store_true', help='Enable verbose output')

    filtered_args = [arg for arg in argv[1:] if len(arg) > 0]
    parsed_args = parser.parse_args(filtered_args)

    verbose = bool(parsed_args.verbose)
    number1 = parsed_args.number1

    if verbose:
        for key, value in vars(parsed_args).items():
            print(f'{key}: {value}')

    result = list(range(1, number1 + 1)) if number1 > 0 else list(range(number1, 0))

    if verbose:
        print(f'Numbers up to {number1}: ', ', '.join(map(str, result)))
    return result


if __name__ == '__main__':
    result = main()
    print(result)
    sys.exit(0)
