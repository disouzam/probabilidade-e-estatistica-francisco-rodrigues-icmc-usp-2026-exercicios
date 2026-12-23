"""
Creates a multiplication table for a given number
"""

import argparse
import sys
from sys import argv


def main() -> list[int]:
    parser = argparse.ArgumentParser(
        description='Creates a multiplication table for a given number'
    )

    parser.add_argument(
        '--multiplication-table-base',
        type=int,
        help='Number for which to create the multiplication table',
    )
    parser.add_argument(
        '--multiplication-table-end', type=int, help='End number for the multiplication table'
    )
    filtered_args = [arg for arg in argv[1:] if len(arg) > 0]
    parsed_args = parser.parse_args(filtered_args)

    base = parsed_args.multiplication_table_base
    end = parsed_args.multiplication_table_end

    for key, value in vars(parsed_args).items():
        print(f'{key}: {value}')

    multiplication_table = [base * i for i in range(1, end + 1)]

    result = multiplication_table

    print(f'Multiplication table for {base}:\n')
    print('=' * 20)
    for i, value in enumerate(multiplication_table, start=1):
        print(f'{base:3d} x {i:3d} = {value:3d}')
    print('=' * 20)
    print('\n')
    return result


if __name__ == '__main__':
    result = main()
    print(result)
    sys.exit(0)
