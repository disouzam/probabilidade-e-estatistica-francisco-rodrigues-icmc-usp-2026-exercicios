"""
Compare two numbers and check which one is larger
"""

import argparse
import sys
from sys import argv


def main() -> float:
    parser = argparse.ArgumentParser(
        description='Compare two numbers and check which one is larger'
    )

    parser.add_argument('number1', type=float, help='First number to compare')
    parser.add_argument('number2', type=float, help='Second number to compare')
    parser.add_argument('-v', '--verbose', action='store_true', help='Enable verbose output')

    filtered_args = [arg for arg in argv[1:] if len(arg) > 0]
    parsed_args = parser.parse_args(filtered_args)

    verbose = bool(parsed_args.verbose)
    number1 = parsed_args.number1
    number2 = parsed_args.number2

    if verbose:
        for key, value in vars(parsed_args).items():
            print(f'{key}: {value}')

    result = number1 if number1 > number2 else number2

    if verbose:
        print(f'Larger number: {result}')
    return result


if __name__ == '__main__':
    result = main()
    print(result)
    sys.exit(0)
