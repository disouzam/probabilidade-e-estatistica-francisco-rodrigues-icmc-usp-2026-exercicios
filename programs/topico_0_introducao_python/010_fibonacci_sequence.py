"""
Build the Fibonacci sequence up to a given number of terms
"""

import argparse
import sys
from sys import argv


def main() -> list[int]:
    description = 'Build the Fibonacci sequence up to a given number of terms'
    parser = argparse.ArgumentParser(description=description)

    parser.add_argument('terms', type=int, help='Number of terms in the Fibonacci sequence')

    filtered_args = [arg for arg in argv[1:] if len(arg) > 0]
    parsed_args = parser.parse_args(filtered_args)

    terms = parsed_args.terms

    fibonacci_sequence = [1, 1]
    print('Fibonacci sequence:\n')
    print('=' * 40)
    if terms == 1:
        print('#1: 1')
        return [1]
    elif terms == 2:
        print('#1: 1')
        print('#2: 1')
        return fibonacci_sequence
    for index, position in enumerate(range(2, terms)):
        if position == 2:
            print('#1: 1')
            print('#2: 1')
        next_term = fibonacci_sequence[-1] + fibonacci_sequence[-2]
        print(f'#{index + 3}: {next_term}')
        fibonacci_sequence.append(next_term)
    print('=' * 40)
    return fibonacci_sequence


if __name__ == '__main__':
    result = main()
    print(result)
    sys.exit(0)
