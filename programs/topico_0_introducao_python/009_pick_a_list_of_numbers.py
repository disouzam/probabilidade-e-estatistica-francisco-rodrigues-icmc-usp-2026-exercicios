"""
Pick a list of numbers and calculate its mean and show the largest and smallest numbers
"""

import argparse
import sys
from sys import argv


def main() -> tuple:
    description = 'Pick a list of numbers and calculate its mean and show the largest and '
    description += 'smallest numbers'
    parser = argparse.ArgumentParser(description=description)

    parser.add_argument('numbers', type=str, nargs='+', help='List of numbers')

    filtered_args = [arg for arg in argv[1:] if len(arg) > 0]
    parsed_args = parser.parse_args(filtered_args)

    numbers_as_str = parsed_args.numbers
    numbers_as_str = numbers_as_str[0]
    numbers_sanitized = numbers_as_str.replace("'", '')
    numbers_sanitized = numbers_sanitized.replace('"', '')
    numbers = numbers_sanitized.split(' ')
    numbers = [float(num) for num in numbers]

    mean = sum(numbers) / len(numbers)
    largest = max(numbers)
    smallest = min(numbers)

    print(f'Mean: {mean}')
    print(f'Largest: {largest}')
    print(f'Smallest: {smallest}')
    return mean, largest, smallest


if __name__ == '__main__':
    result = main()
    print(result)
    sys.exit(0)
