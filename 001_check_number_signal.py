"""
Simple program to check number signal
"""

import argparse
import sys
from sys import argv


def main() -> str:
    parser = argparse.ArgumentParser(description='Check number signal')

    parser.add_argument('number1', type=float, help='Number to check')
    parser.add_argument('-v', '--verbose', action='store_true', help='Enable verbose output')

    filtered_args = [arg for arg in argv[1:] if len(arg) > 0]
    parsed_args = parser.parse_args(filtered_args)

    verbose = bool(parsed_args.verbose)
    number1 = parsed_args.number1

    if verbose:
        for key, value in vars(parsed_args).items():
            print(f'{key}: {value}')

    if number1 > 0:
        result = 'positive'
    elif number1 < 0:
        result = 'negative'
    else:
        result = 'zero'

    if verbose:
        print(f'Number signal: {result}')
    return result


if __name__ == '__main__':
    result = main()
    print(result)
    sys.exit(0)
