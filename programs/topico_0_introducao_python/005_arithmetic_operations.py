"""
Process arithmetic operations
"""

import argparse
import sys
from sys import argv


def main() -> list[int]:
    parser = argparse.ArgumentParser(description='Process arithmetic operations')

    parser.add_argument(
        '--number1',
        type=float,
        required=True,
        help='Left side operand',
    )
    parser.add_argument('--number2', type=float, required=True, help='Right side operand')
    parser.add_argument(
        '--operation',
        type=str,
        choices=['add', 'sub', 'mul', 'div', '+', '-', '*', '/'],
        help='Arithmetic operation to perform',
    )

    filtered_args = [arg for arg in argv[1:] if len(arg) > 0]
    parsed_args = parser.parse_args(filtered_args)

    number1 = parsed_args.number1
    number2 = parsed_args.number2
    operation = parsed_args.operation

    for key, value in vars(parsed_args).items():
        print(f'{key}: {value}')

    if operation in ['add', '+']:
        result = number1 + number2
        display_str = f'{number1} + {number2} = {result}'
    elif operation in ['sub', '-']:
        result = number1 - number2
        display_str = f'{number1} - {number2} = {result}'
    elif operation in ['mul', '*']:
        result = number1 * number2
        display_str = f'{number1} * {number2} = {result}'
    elif operation in ['div', '/']:
        if number2 == 0:
            raise ValueError('Division by zero is not allowed')
        result = number1 / number2
        display_str = f'{number1} / {number2} = {result}'
    else:
        raise ValueError(f'Unsupported operation: {operation}')

    print(f'Arithmetic operation result for {number1} and {number2}:\n')
    print('=' * 20)
    print(display_str)
    print('=' * 20)
    print('\n')
    return result


if __name__ == '__main__':
    result = main()
    print(result)
    sys.exit(0)
